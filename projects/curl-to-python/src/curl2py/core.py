"""Pure stdlib curl-to-Python (httpx / requests) converter."""

from __future__ import annotations

import json
import shlex

_VALID_LIBS = {"httpx", "requests"}


def convert_curl(command: str, library: str = "httpx") -> dict:
    """Convert a ``curl`` command string into a Python snippet."""
    lib = library.strip().lower()
    if lib not in _VALID_LIBS:
        raise ValueError(f"library must be one of {sorted(_VALID_LIBS)}")

    cleaned = command.replace("\\\r\n", " ").replace("\\\n", " ").strip()
    if not cleaned:
        raise ValueError("command must not be empty")

    try:
        tokens = shlex.split(cleaned)
    except ValueError as exc:
        raise ValueError(f"invalid shell quoting: {exc}") from exc

    if tokens and tokens[0] == "curl":
        tokens = tokens[1:]

    method: str | None = None
    url: str | None = None
    headers: dict[str, str] = {}
    data: str | None = None
    auth: tuple[str, str] | None = None

    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok in {"-X", "--request"} and i + 1 < len(tokens):
            method = tokens[i + 1].upper()
            i += 2
        elif tok in {"-H", "--header"} and i + 1 < len(tokens):
            hdr = tokens[i + 1]
            if ":" in hdr:
                k, v = hdr.split(":", 1)
                headers[k.strip()] = v.strip()
            i += 2
        elif tok in {"-d", "--data", "--data-raw"} and i + 1 < len(tokens):
            data = tokens[i + 1]
            i += 2
        elif tok in {"-u", "--user"} and i + 1 < len(tokens):
            user_pass = tokens[i + 1]
            if ":" in user_pass:
                u, p = user_pass.split(":", 1)
                auth = (u, p)
            else:
                auth = (user_pass, "")
            i += 2
        elif tok.startswith("http://") or tok.startswith("https://"):
            url = tok
            i += 1
        else:
            i += 1

    if not url:
        raise ValueError("no URL found in curl command")

    if method is None:
        method = "POST" if data is not None else "GET"

    args = [f"    {url!r},"]
    if headers:
        args.append(f"    headers={headers!r},")
    if auth is not None:
        args.append(f"    auth={auth!r},")
    if data is not None:
        ct = next((v for k, v in headers.items() if k.lower() == "content-type"), "")
        if "json" in ct.lower():
            try:
                parsed = json.loads(data)
                args.append(f"    json={parsed!r},")
            except json.JSONDecodeError:
                args.append(f"    data={data!r},")
        else:
            args.append(f"    data={data!r},")

    code = (
        f"import {lib}\n\n"
        f"response = {lib}.{method.lower()}(\n"
        + "\n".join(args)
        + "\n)\n"
        "print(response.status_code, response.text)"
    )
    return {
        "code": code,
        "method": method,
        "url": url,
        "headers": headers,
        "has_data": data is not None,
    }

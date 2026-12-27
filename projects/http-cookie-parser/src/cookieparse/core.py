"""Pure stdlib HTTP Cookie / Set-Cookie header parser."""

from __future__ import annotations

_KNOWN_ATTRS = {
    "domain",
    "expires",
    "httponly",
    "max-age",
    "partitioned",
    "path",
    "samesite",
    "secure",
}


def parse_cookie_header(header: str) -> dict:
    """Parse an HTTP ``Cookie`` or ``Set-Cookie`` header string."""
    raw = header.strip()
    if not raw:
        raise ValueError("header must not be empty")

    explicit_set_cookie = False
    lower = raw.lower()
    if lower.startswith("set-cookie:"):
        explicit_set_cookie = True
        raw = raw.split(":", 1)[1].strip()
    elif lower.startswith("cookie:"):
        raw = raw.split(":", 1)[1].strip()

    segments = [seg.strip() for seg in raw.split(";") if seg.strip()]
    if not segments:
        raise ValueError("header must contain at least one cookie")

    is_set_cookie = explicit_set_cookie
    if not is_set_cookie:
        for seg in segments[1:]:
            attr_name = seg.split("=", 1)[0].strip().lower()
            if attr_name in _KNOWN_ATTRS:
                is_set_cookie = True
                break

    cookies: dict[str, str] = {}
    attributes: dict[str, str | bool] = {}
    warnings: list[str] = []

    if is_set_cookie:
        first = segments[0]
        if "=" in first:
            name, val = first.split("=", 1)
            cookies[name.strip()] = val.strip()
        for seg in segments[1:]:
            if "=" in seg:
                attr_k, attr_v = seg.split("=", 1)
                attributes[attr_k.strip().lower()] = attr_v.strip()
            else:
                attributes[seg.strip().lower()] = True

        if "secure" not in attributes:
            warnings.append("Missing Secure attribute.")
        if "httponly" not in attributes:
            warnings.append("Missing HttpOnly attribute.")
        mode = "set_cookie"
    else:
        for seg in segments:
            if "=" in seg:
                name, val = seg.split("=", 1)
                cookies[name.strip()] = val.strip()
        mode = "cookie"

    return {
        "mode": mode,
        "cookies": cookies,
        "attributes": attributes,
        "warnings": warnings,
    }

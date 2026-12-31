"""Core logic for parsing HTTP Proxy-Authenticate headers."""

from __future__ import annotations

import re
from typing import Any

_PARAM_RE = re.compile(r'([A-Za-z0-9\-_]+)\s*=\s*(?:"([^"]*)"|([^,\s]+))')


def parse_proxy_auth(header: str) -> dict[str, Any]:
    """Parse an HTTP Proxy-Authenticate challenge header."""
    if not isinstance(header, str) or not header.strip():
        msg = "Proxy-Authenticate header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("proxy-authenticate:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Proxy-Authenticate header must contain a scheme."
        raise ValueError(msg)

    parts = raw.split(None, 1)
    scheme = parts[0]
    params: dict[str, str] = {}
    if len(parts) == 2:
        for match in _PARAM_RE.finditer(parts[1]):
            key = match.group(1).lower()
            val = match.group(2) if match.group(2) is not None else match.group(3)
            params[key] = val

    return {
        "scheme": scheme,
        "realm": params.get("realm"),
        "params": params,
    }

"""Core logic for building HTTP Basic Proxy-Authorization headers."""

from __future__ import annotations

import base64
from typing import Any


def build_proxy_auth(username: str, password: str) -> dict[str, Any]:
    """Build a Basic Proxy-Authorization header and base64 token."""
    if not isinstance(username, str) or not username:
        msg = "username must be a non-empty string."
        raise ValueError(msg)
    if ":" in username:
        msg = "username must not contain ':'."
        raise ValueError(msg)

    raw = f"{username}:{password}".encode()
    token = base64.b64encode(raw).decode("ascii")
    return {
        "header": f"Basic {token}",
        "token": token,
    }

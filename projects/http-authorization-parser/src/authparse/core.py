"""Core logic for parsing HTTP Authorization headers."""

from __future__ import annotations

import base64
import binascii
from typing import Any


def parse_auth_header(header: str) -> dict[str, Any]:
    """Parse an HTTP Authorization header into scheme, length, and masked details."""
    if not isinstance(header, str) or not header.strip():
        msg = "Authorization header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("authorization:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Authorization header must contain a scheme and credentials."
        raise ValueError(msg)

    parts = raw.split(None, 1)
    if len(parts) != 2 or not parts[1].strip():
        msg = "Authorization header must have '<scheme> <credentials>' format."
        raise ValueError(msg)

    scheme = parts[0]
    token = parts[1].strip()
    scheme_lower = scheme.lower()
    details: dict[str, Any] = {}

    if scheme_lower == "basic":
        try:
            decoded = base64.b64decode(token, validate=True).decode("utf-8")
        except (binascii.Error, UnicodeDecodeError):
            details["valid_base64"] = False
        else:
            details["valid_base64"] = True
            if ":" in decoded:
                username, password = decoded.split(":", 1)
                details["username"] = username
                details["has_password"] = bool(password)
                details["password_masked"] = "*" * len(password)
            else:
                details["username"] = decoded
                details["has_password"] = False
    elif scheme_lower == "bearer":
        segments = token.split(".")
        details["dot_segments"] = len(segments)
        details["looks_like_jwt"] = len(segments) == 3 and all(segments)
    else:
        details["custom_scheme"] = True

    return {
        "scheme": scheme,
        "token_length": len(token),
        "details": details,
    }

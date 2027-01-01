"""Core logic for parsing HTTP Origin request headers."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlsplit


def parse_origin(header: str) -> dict[str, Any]:
    """Parse an HTTP Origin header value."""
    if not isinstance(header, str) or not header.strip():
        msg = "Origin header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("origin:"):
        raw = raw.split(":", 1)[1].strip()
    if raw.lower() == "null":
        return {
            "origin": "null",
            "is_null": True,
            "scheme": None,
            "host": None,
            "port": None,
        }

    parts = urlsplit(raw)
    if not parts.scheme or not parts.netloc:
        msg = f"Invalid Origin header (missing scheme or host): {raw!r}."
        raise ValueError(msg)

    return {
        "origin": f"{parts.scheme.lower()}://{parts.netloc.lower()}",
        "is_null": False,
        "scheme": parts.scheme.lower(),
        "host": (parts.hostname or parts.netloc).lower(),
        "port": parts.port,
    }

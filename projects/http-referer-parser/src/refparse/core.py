"""Core logic for parsing HTTP Referer request headers."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlsplit


def parse_referer(header: str) -> dict[str, Any]:
    """Parse an HTTP Referer header into origin, host, path, and query presence."""
    if not isinstance(header, str) or not header.strip():
        msg = "Referer header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("referer:"):
        raw = raw.split(":", 1)[1].strip()
    parts = urlsplit(raw)
    if not parts.scheme or not parts.netloc:
        msg = f"Invalid Referer URL (missing scheme or host): {raw!r}."
        raise ValueError(msg)

    origin = f"{parts.scheme.lower()}://{parts.netloc.lower()}"
    return {
        "url": raw,
        "origin": origin,
        "host": (parts.hostname or parts.netloc).lower(),
        "path": parts.path or "/",
        "has_query": bool(parts.query),
    }

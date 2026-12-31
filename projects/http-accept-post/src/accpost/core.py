"""Core logic for parsing HTTP Accept-Post headers."""

from __future__ import annotations

from typing import Any


def parse_accept_post(header: str) -> dict[str, Any]:
    """Parse an HTTP Accept-Post header into deduplicated media types."""
    if not isinstance(header, str) or not header.strip():
        msg = "Accept-Post header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("accept-post:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Accept-Post header must contain at least one media type."
        raise ValueError(msg)

    seen: set[str] = set()
    media_types: list[str] = []
    for part in raw.split(","):
        token = part.split(";", 1)[0].strip().lower()
        if not token or token in seen:
            continue
        seen.add(token)
        media_types.append(token)

    if not media_types:
        msg = "Accept-Post header must contain at least one media type."
        raise ValueError(msg)

    accepts_json = any(mt == "application/json" or mt.endswith("+json") for mt in media_types)
    return {
        "media_types": media_types,
        "accepts_json": accepts_json,
        "count": len(media_types),
    }

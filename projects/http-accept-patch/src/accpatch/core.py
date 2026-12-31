"""Core logic for parsing HTTP Accept-Patch headers."""

from __future__ import annotations

from typing import Any


def parse_accept_patch(header: str) -> dict[str, Any]:
    """Parse an HTTP Accept-Patch header into deduplicated media types."""
    if not isinstance(header, str) or not header.strip():
        msg = "Accept-Patch header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("accept-patch:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Accept-Patch header must contain at least one media type."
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
        msg = "Accept-Patch header must contain at least one media type."
        raise ValueError(msg)

    return {
        "media_types": media_types,
        "supports_merge_patch": "application/merge-patch+json" in seen,
        "supports_json_patch": "application/json-patch+json" in seen,
    }

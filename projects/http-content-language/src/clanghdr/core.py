"""Core logic for parsing HTTP Content-Language headers."""

from __future__ import annotations

from typing import Any


def parse_content_language(header: str) -> dict[str, Any]:
    """Parse an HTTP Content-Language header into tags and primary languages."""
    if not isinstance(header, str) or not header.strip():
        msg = "Content-Language header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("content-language:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Content-Language header must contain at least one language tag."
        raise ValueError(msg)

    seen: set[str] = set()
    tags: list[str] = []
    primary_seen: set[str] = set()
    primary_languages: list[str] = []

    for part in raw.split(","):
        tag = part.strip()
        if not tag:
            continue
        key = tag.lower()
        if key in seen:
            continue
        seen.add(key)
        tags.append(tag)
        primary = key.split("-", 1)[0]
        if primary not in primary_seen:
            primary_seen.add(primary)
            primary_languages.append(primary)

    if not tags:
        msg = "Content-Language header must contain at least one language tag."
        raise ValueError(msg)

    return {
        "tags": tags,
        "primary_languages": primary_languages,
        "count": len(tags),
    }

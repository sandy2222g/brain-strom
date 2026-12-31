"""Core logic for parsing HTTP Pragma headers."""

from __future__ import annotations

from typing import Any


def parse_pragma(header: str) -> dict[str, Any]:
    """Parse an HTTP Pragma header into normalized directives."""
    if not isinstance(header, str) or not header.strip():
        msg = "Pragma header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("pragma:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Pragma header must contain at least one directive."
        raise ValueError(msg)

    seen: set[str] = set()
    directives: list[str] = []
    for part in raw.split(","):
        token = part.strip().lower()
        if not token or token in seen:
            continue
        seen.add(token)
        directives.append(token)

    if not directives:
        msg = "Pragma header must contain at least one directive."
        raise ValueError(msg)

    no_cache = "no-cache" in directives
    cache_control_equivalent = "no-cache" if no_cache else ""
    return {
        "directives": directives,
        "no_cache": no_cache,
        "cache_control_equivalent": cache_control_equivalent,
    }

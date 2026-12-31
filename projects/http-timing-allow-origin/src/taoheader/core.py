"""Core logic for parsing HTTP Timing-Allow-Origin headers."""

from __future__ import annotations

from typing import Any


def parse_tao(header: str) -> dict[str, Any]:
    """Parse an HTTP Timing-Allow-Origin header value."""
    if not isinstance(header, str) or not header.strip():
        msg = "Timing-Allow-Origin header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("timing-allow-origin:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Timing-Allow-Origin header must contain at least one origin."
        raise ValueError(msg)

    seen: set[str] = set()
    origins: list[str] = []
    for part in raw.split(","):
        origin = part.strip()
        if not origin or origin in seen:
            continue
        seen.add(origin)
        origins.append(origin)

    if not origins:
        msg = "Timing-Allow-Origin header must contain at least one origin."
        raise ValueError(msg)

    return {
        "origins": origins,
        "wildcard": "*" in seen,
        "count": len(origins),
    }

"""Core logic for parsing RFC 7240 HTTP Prefer headers."""

from __future__ import annotations

from typing import Any


def parse_prefer(header: str) -> dict[str, Any]:
    """Parse an RFC 7240 HTTP Prefer header value."""
    if not isinstance(header, str) or not header.strip():
        msg = "Prefer header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("prefer:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Prefer header must contain at least one preference."
        raise ValueError(msg)

    preferences: dict[str, str | bool] = {}
    for part in raw.split(","):
        segment = part.split(";", 1)[0].strip()
        if not segment:
            continue
        if "=" in segment:
            key, val = segment.split("=", 1)
            clean_key = key.strip().lower()
            clean_val = val.strip().strip('"')
            if clean_key:
                preferences[clean_key] = clean_val
        else:
            preferences[segment.lower()] = True

    if not preferences:
        msg = "Prefer header must contain at least one preference."
        raise ValueError(msg)

    return {
        "preferences": preferences,
        "respond_async": bool(preferences.get("respond-async", False)),
        "count": len(preferences),
    }

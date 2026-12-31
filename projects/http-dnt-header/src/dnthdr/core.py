"""Core logic for parsing HTTP DNT (Do Not Track) headers."""

from __future__ import annotations

from typing import Any


def parse_dnt(header: str) -> dict[str, Any]:
    """Parse an HTTP DNT header value ('0' or '1')."""
    if not isinstance(header, str) or not header.strip():
        msg = "DNT header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("dnt:"):
        raw = raw.split(":", 1)[1].strip()
    if raw not in {"0", "1"}:
        msg = f"Invalid DNT value: {raw!r}. Expected '0' or '1'."
        raise ValueError(msg)

    do_not_track = raw == "1"
    meaning = (
        "User requests not to be tracked across sites."
        if do_not_track
        else "User consents to tracking."
    )
    return {
        "value": raw,
        "do_not_track": do_not_track,
        "meaning": meaning,
    }

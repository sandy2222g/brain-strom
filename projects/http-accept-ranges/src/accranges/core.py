"""Core logic for inspecting HTTP Accept-Ranges headers."""

from __future__ import annotations

from typing import Any


def check_accept_ranges(header: str) -> dict[str, Any]:
    """Inspect an HTTP Accept-Ranges header value."""
    if not isinstance(header, str) or not header.strip():
        msg = "Accept-Ranges header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("accept-ranges:"):
        raw = raw.split(":", 1)[1].strip()
    unit = raw.lower()
    if unit not in {"bytes", "none"}:
        msg = f"Unsupported Accept-Ranges unit: {raw!r}. Expected 'bytes' or 'none'."
        raise ValueError(msg)

    supports = unit == "bytes"
    return {
        "unit": unit,
        "supports_ranges": supports,
        "supports_resuming": supports,
    }

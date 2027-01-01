"""Core logic for checking HTTP Range header units."""

from __future__ import annotations

from typing import Any


def check_range_unit(header: str) -> dict[str, Any]:
    """Extract and validate the unit from an HTTP Range header."""
    if not isinstance(header, str) or not header.strip():
        msg = "Range header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("range:"):
        raw = raw.split(":", 1)[1].strip()
    if "=" not in raw:
        msg = f"Malformed Range header (missing '='): {raw!r}."
        raise ValueError(msg)

    unit = raw.split("=", 1)[0].strip().lower()
    if not unit:
        msg = "Range header unit must not be empty."
        raise ValueError(msg)

    is_bytes = unit == "bytes"
    return {
        "unit": unit,
        "is_bytes": is_bytes,
        "supported": is_bytes,
    }

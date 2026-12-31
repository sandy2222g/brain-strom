"""Core logic for building HTTP Range and Content-Range headers."""

from __future__ import annotations

from typing import Any


def build_content_range(
    start: int,
    end: int,
    total: int | None = None,
    unit: str = "bytes",
) -> dict[str, Any]:
    """Build HTTP Range and Content-Range header values."""
    clean_unit = unit.strip() or "bytes"
    if isinstance(start, bool) or not isinstance(start, int) or start < 0:
        msg = "start must be a non-negative integer."
        raise ValueError(msg)
    if isinstance(end, bool) or not isinstance(end, int) or end < start:
        msg = "end must be an integer greater than or equal to start."
        raise ValueError(msg)
    if total is not None:
        if isinstance(total, bool) or not isinstance(total, int) or total <= 0:
            msg = "total must be a positive integer when provided."
            raise ValueError(msg)
        if end >= total:
            msg = "end must be strictly less than total."
            raise ValueError(msg)

    total_str = "*" if total is None else str(total)
    return {
        "content_range": f"{clean_unit} {start}-{end}/{total_str}",
        "range_request": f"{clean_unit}={start}-{end}",
        "length": end - start + 1,
    }

"""Core logic for evaluating HTTP Age header freshness."""

from __future__ import annotations

from typing import Any


def compute_age(age_seconds: int, max_age_seconds: int) -> dict[str, Any]:
    """Compute cache freshness from HTTP Age and max-age values."""
    if isinstance(age_seconds, bool) or not isinstance(age_seconds, int) or age_seconds < 0:
        msg = "age_seconds must be a non-negative integer."
        raise ValueError(msg)
    if (
        isinstance(max_age_seconds, bool)
        or not isinstance(max_age_seconds, int)
        or max_age_seconds < 0
    ):
        msg = "max_age_seconds must be a non-negative integer."
        raise ValueError(msg)

    remaining = max(0, max_age_seconds - age_seconds)
    fresh = age_seconds < max_age_seconds
    percent_used = (
        round((age_seconds / max_age_seconds) * 100, 1)
        if max_age_seconds > 0
        else 100.0
    )
    return {
        "age": age_seconds,
        "max_age": max_age_seconds,
        "remaining_seconds": remaining,
        "fresh": fresh,
        "percent_used": percent_used,
    }

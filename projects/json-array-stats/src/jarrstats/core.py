"""Pure stdlib summary statistics for numeric JSON arrays."""

from __future__ import annotations

import math
import statistics
from typing import Any


def compute_stats(values: list[Any]) -> dict:
    """Compute descriptive statistics for a non-empty list of finite numbers."""
    if not isinstance(values, list) or not values:
        raise ValueError("values must be a non-empty list of numbers")

    nums: list[float] = []
    for item in values:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise ValueError(f"non-numeric value in array: {item!r}")
        if not math.isfinite(item):
            raise ValueError(f"non-finite value in array: {item!r}")
        nums.append(float(item))

    low = min(nums)
    high = max(nums)
    stdev = statistics.stdev(nums) if len(nums) > 1 else 0.0
    return {
        "count": len(nums),
        "sum": round(sum(nums), 4),
        "mean": round(statistics.fmean(nums), 4),
        "median": round(statistics.median(nums), 4),
        "min": round(low, 4),
        "max": round(high, 4),
        "range": round(high - low, 4),
        "stdev": round(stdev, 4),
    }

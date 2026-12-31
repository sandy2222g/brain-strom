from __future__ import annotations

import re
from typing import Any

_NUMBER_RE = re.compile(r"-?\d+(?:\.\d+)?")


def extract_numbers(text: str) -> dict[str, Any]:
    """Extract signed integers and floats from text with count, sum, min, and max."""
    numbers = [float(match) for match in _NUMBER_RE.findall(text)]
    if not numbers:
        return {
            "numbers": [],
            "count": 0,
            "sum": 0.0,
            "min": None,
            "max": None,
        }

    return {
        "numbers": numbers,
        "count": len(numbers),
        "sum": sum(numbers),
        "min": min(numbers),
        "max": max(numbers),
    }

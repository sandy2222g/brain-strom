from __future__ import annotations

import string
from typing import Any


def count_digits(text: str) -> dict[str, Any]:
    """Count occurrences of ASCII digits 0-9 and identify the most common digit."""
    by_digit = dict.fromkeys(string.digits, 0)
    for ch in text:
        if ch in by_digit:
            by_digit[ch] += 1

    total = sum(by_digit.values())
    most_common = max(by_digit, key=lambda d: by_digit[d]) if total > 0 else None
    return {
        "total": total,
        "by_digit": by_digit,
        "most_common": most_common,
    }

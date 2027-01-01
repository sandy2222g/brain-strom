from __future__ import annotations

import string
from collections import Counter
from typing import Any

_PUNCT_SET = frozenset(string.punctuation)


def count_punctuation(text: str) -> dict[str, Any]:
    """Count ASCII punctuation characters and identify the most common."""
    counts: Counter[str] = Counter(ch for ch in text if ch in _PUNCT_SET)
    sorted_items = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    by_char = dict(sorted_items)
    total = sum(counts.values())
    most_common = sorted_items[0][0] if sorted_items else None
    return {
        "total": total,
        "by_char": by_char,
        "most_common": most_common,
    }

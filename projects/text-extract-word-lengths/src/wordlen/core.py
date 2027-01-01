from __future__ import annotations

import re
from collections import Counter
from typing import Any

_WORD_RE = re.compile(r"\b\w+\b")


def word_length_histogram(text: str) -> dict[str, Any]:
    """Count alphanumeric words grouped by character length."""
    words = _WORD_RE.findall(text)
    if not words:
        return {
            "histogram": {},
            "total_words": 0,
            "avg_length": 0.0,
            "max_length": 0,
        }

    counts: Counter[int] = Counter(len(w) for w in words)
    histogram = {str(length): counts[length] for length in sorted(counts)}
    total_len = sum(len(w) for w in words)
    return {
        "histogram": histogram,
        "total_words": len(words),
        "avg_length": round(total_len / len(words), 2),
        "max_length": max(counts),
    }

from __future__ import annotations

import re
from collections import Counter
from typing import Any

_WORD_RE = re.compile(r"\b\w+\b")


def count_words_freq(text: str, top_n: int = 10) -> dict[str, Any]:
    """Count lowercased word frequencies and return the top N sorted by count desc then word asc."""
    if top_n < 1 or top_n > 100:
        raise ValueError(f"top_n must be between 1 and 100, got {top_n}.")

    counts: Counter[str] = Counter(w.lower() for w in _WORD_RE.findall(text))
    sorted_items = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    items = [{"word": word, "count": count} for word, count in sorted_items[:top_n]]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(counts),
    }

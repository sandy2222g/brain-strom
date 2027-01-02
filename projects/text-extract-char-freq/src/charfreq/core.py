from __future__ import annotations

from collections import Counter
from typing import Any


def char_frequency(
    text: str,
    top_n: int = 10,
    ignore_whitespace: bool = True,
) -> dict[str, Any]:
    """Compute character frequencies and return the top N sorted by count desc then char asc."""
    if top_n < 1 or top_n > 100:
        raise ValueError(f"top_n must be between 1 and 100, got {top_n}.")

    chars = [ch for ch in text if not (ignore_whitespace and ch.isspace())]
    counts: Counter[str] = Counter(chars)
    sorted_items = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    items = [{"char": ch, "count": count} for ch, count in sorted_items[:top_n]]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(counts),
    }

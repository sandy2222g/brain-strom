from __future__ import annotations

import re
from collections import Counter
from typing import Any

_WORD_RE = re.compile(r"\b\w+\b")


def lexical_diversity(text: str) -> dict[str, Any]:
    """Compute total words, unique words, type-token ratio, and hapax legomena count."""
    words = [w.lower() for w in _WORD_RE.findall(text)]
    if not words:
        return {
            "total_words": 0,
            "unique_words": 0,
            "ratio": 0.0,
            "hapax_count": 0,
        }

    counts = Counter(words)
    total = len(words)
    unique = len(counts)
    hapax = sum(1 for c in counts.values() if c == 1)
    return {
        "total_words": total,
        "unique_words": unique,
        "ratio": round(unique / total, 4),
        "hapax_count": hapax,
    }

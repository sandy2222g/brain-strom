"""Pure stdlib Unicode category counter."""

import unicodedata
from collections import Counter


def unicode_categories(text: str) -> dict[str, int | dict[str, int]]:
    """Count characters per Unicode general category."""
    counts = Counter(unicodedata.category(ch) for ch in text)
    return {
        "total": len(text),
        "categories": dict(sorted(counts.items())),
    }

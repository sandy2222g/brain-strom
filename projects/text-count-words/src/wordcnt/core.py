from __future__ import annotations

import re

_WORD_RE = re.compile(r"\b\w+\b")


def count_words(text: str, min_length: int = 1) -> dict[str, int | float | str]:
    """Count total words, unique words, longest word, and average word length."""
    if min_length < 1:
        raise ValueError("min_length must be >= 1.")

    words = [w for w in _WORD_RE.findall(text) if len(w) >= min_length]
    if not words:
        return {
            "total_words": 0,
            "unique_words": 0,
            "longest_word": "",
            "avg_length": 0.0,
        }

    unique_words = len({w.lower() for w in words})
    longest_word = max(words, key=len)
    avg_length = round(sum(len(w) for w in words) / len(words), 2)

    return {
        "total_words": len(words),
        "unique_words": unique_words,
        "longest_word": longest_word,
        "avg_length": avg_length,
    }

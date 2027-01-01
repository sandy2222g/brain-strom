from __future__ import annotations

import re
from typing import Any

_SPLIT_RE = re.compile(r"[.!?]+")


def analyze_sentence_lengths(text: str) -> dict[str, Any]:
    """Split prose on . ! ? and report per-sentence word count statistics."""
    if not text or not text.strip():
        return {
            "sentence_count": 0,
            "min_words": 0,
            "max_words": 0,
            "avg_words": 0.0,
            "word_counts": [],
        }

    word_counts = [
        len(part.split())
        for part in _SPLIT_RE.split(text)
        if part.strip()
    ]
    if not word_counts:
        return {
            "sentence_count": 0,
            "min_words": 0,
            "max_words": 0,
            "avg_words": 0.0,
            "word_counts": [],
        }

    return {
        "sentence_count": len(word_counts),
        "min_words": min(word_counts),
        "max_words": max(word_counts),
        "avg_words": round(sum(word_counts) / len(word_counts), 2),
        "word_counts": word_counts,
    }

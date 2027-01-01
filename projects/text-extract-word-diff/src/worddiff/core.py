from __future__ import annotations

import difflib
from typing import Any


def diff_words(left: str, right: str) -> dict[str, Any]:
    """Compare two texts word-by-word using difflib.SequenceMatcher."""
    left_words = left.split()
    right_words = right.split()

    matcher = difflib.SequenceMatcher(None, left_words, right_words)
    added: list[str] = []
    removed: list[str] = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in {"replace", "delete"}:
            removed.extend(left_words[i1:i2])
        if tag in {"replace", "insert"}:
            added.extend(right_words[j1:j2])

    return {
        "similarity": round(matcher.ratio(), 4),
        "added": added,
        "removed": removed,
        "equal": left_words == right_words,
    }

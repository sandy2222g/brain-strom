from __future__ import annotations

import re
from typing import Any

_PARA_SPLIT_RE = re.compile(r"(?:\r?\n\s*){2,}")


def count_paragraphs(text: str) -> dict[str, Any]:
    """Split text on blank lines and return paragraph count, word counts, and avg words."""
    if not text or not text.strip():
        return {"paragraph_count": 0, "word_counts": [], "avg_words": 0.0}

    blocks = [block.strip() for block in _PARA_SPLIT_RE.split(text.strip()) if block.strip()]
    word_counts = [len(block.split()) for block in blocks]
    avg_words = round(sum(word_counts) / len(word_counts), 2) if word_counts else 0.0
    return {
        "paragraph_count": len(word_counts),
        "word_counts": word_counts,
        "avg_words": avg_words,
    }

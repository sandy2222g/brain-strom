"""Core logic for counting word and character n-grams."""

from __future__ import annotations

import re
from collections import Counter
from typing import Any

_WORD_RE = re.compile(r"[a-z0-9]+")
VALID_MODES = {"word", "char"}


def count_ngrams(
    text: str,
    n: int = 2,
    mode: str = "word",
    top_k: int = 10,
) -> dict[str, Any]:
    """Count word or character n-grams in text."""
    if mode not in VALID_MODES:
        msg = f"Invalid mode '{mode}'. Choose from: word, char."
        raise ValueError(msg)
    if isinstance(n, bool) or not isinstance(n, int) or n < 1 or n > 6:
        msg = "n must be an integer between 1 and 6."
        raise ValueError(msg)
    if isinstance(top_k, bool) or not isinstance(top_k, int) or top_k < 1 or top_k > 100:
        msg = "top_k must be an integer between 1 and 100."
        raise ValueError(msg)

    lowered = text.lower()
    if mode == "word":
        tokens = _WORD_RE.findall(lowered)
        grams = [" ".join(tokens[i : i + n]) for i in range(max(0, len(tokens) - n + 1))]
    else:
        collapsed = re.sub(r"\s+", " ", lowered).strip()
        grams = [collapsed[i : i + n] for i in range(max(0, len(collapsed) - n + 1))]

    counts = Counter(grams)
    top = [{"gram": gram, "count": cnt} for gram, cnt in counts.most_common(top_k)]
    return {
        "mode": mode,
        "n": n,
        "total_ngrams": len(grams),
        "unique_ngrams": len(counts),
        "top": top,
    }

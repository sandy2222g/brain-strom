"""Pure stdlib word and bigram frequency counter."""

from __future__ import annotations

import itertools
import re
from collections import Counter

_WORD_RE = re.compile(r"[A-Za-z0-9']+")
_STOPWORDS = frozenset(
    {
        "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
        "in", "is", "it", "of", "on", "or", "that", "the", "to", "with",
    }
)


def count_frequencies(
    text: str,
    top_n: int = 10,
    ignore_stopwords: bool = False,
) -> dict:
    """Return top word and bigram frequencies for ``text``."""
    if isinstance(top_n, bool) or not isinstance(top_n, int) or top_n < 1 or top_n > 100:
        raise ValueError("top_n must be an integer between 1 and 100")

    tokens = [tok.lower() for tok in _WORD_RE.findall(text)]
    if ignore_stopwords:
        tokens = [tok for tok in tokens if tok not in _STOPWORDS]

    total = len(tokens)
    word_counts = Counter(tokens)
    words = [
        {
            "token": tok,
            "count": count,
            "percent": round((count / total) * 100.0, 2) if total else 0.0,
        }
        for tok, count in word_counts.most_common(top_n)
    ]

    bigram_counts = Counter(f"{a} {b}" for a, b in itertools.pairwise(tokens))
    bigrams = [
        {"token": bg, "count": count}
        for bg, count in bigram_counts.most_common(top_n)
    ]

    return {
        "total_tokens": total,
        "unique_tokens": len(word_counts),
        "words": words,
        "bigrams": bigrams,
    }

"""Pure stdlib text statistics analyzer."""

from __future__ import annotations

import re
from collections import Counter

_WORD_RE = re.compile(r"[A-Za-z0-9']+")
_SENTENCE_RE = re.compile(r"[.!?]+")


def analyze_text(text: str, wpm: int = 200) -> dict:
    """Compute counts, reading time, and top 10 lowercased words for ``text``."""
    if isinstance(wpm, bool) or not isinstance(wpm, int) or wpm < 1:
        raise ValueError("wpm must be an integer >= 1")

    chars = len(text)
    chars_no_spaces = sum(1 for ch in text if not ch.isspace())
    words_list = [w.lower() for w in _WORD_RE.findall(text)]
    word_count = len(words_list)
    counts = Counter(words_list)
    top_words = [{"word": w, "count": c} for w, c in counts.most_common(10)]

    sentences = len(_SENTENCE_RE.findall(text)) if text.strip() else 0
    if text.strip() and sentences == 0:
        sentences = 1
    paragraphs = len([p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]) if text.strip() else 0
    lines = len(text.splitlines()) if text else 0
    reading_minutes = round(word_count / wpm, 2) if word_count else 0.0

    return {
        "chars": chars,
        "chars_no_spaces": chars_no_spaces,
        "words": word_count,
        "unique_words": len(counts),
        "sentences": sentences,
        "paragraphs": paragraphs,
        "lines": lines,
        "reading_minutes": reading_minutes,
        "top_words": top_words,
    }

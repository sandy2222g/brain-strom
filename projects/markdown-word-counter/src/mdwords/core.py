"""Pure stdlib Markdown prose word counter."""

from __future__ import annotations

import re

_FENCE_BLOCK_RE = re.compile(r"```[\s\S]*?```|~~~[\s\S]*?~~~")
_INLINE_CODE_RE = re.compile(r"`[^`]*`")
_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\([^)]*\)")
_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_HEADING_RE = re.compile(r"^\s*#{1,6}\s+\S", re.MULTILINE)
_WORD_RE = re.compile(r"[A-Za-z0-9']+")


def count_markdown(text: str, wpm: int = 200) -> dict:
    """Count prose vs raw words in a Markdown document."""
    if isinstance(wpm, bool) or not isinstance(wpm, int) or wpm < 1:
        raise ValueError("wpm must be an integer >= 1")

    raw_words = len(_WORD_RE.findall(text))
    code_blocks = len(_FENCE_BLOCK_RE.findall(text))
    without_fences = _FENCE_BLOCK_RE.sub(" ", text)
    headings = len(_HEADING_RE.findall(without_fences))

    prose = _INLINE_CODE_RE.sub(" ", without_fences)
    prose = _IMAGE_RE.sub(r"\1", prose)
    prose = _LINK_RE.sub(r"\1", prose)
    prose = _HTML_TAG_RE.sub(" ", prose)
    prose_words = len(_WORD_RE.findall(prose))
    reading_minutes = round(prose_words / wpm, 2) if prose_words else 0.0

    return {
        "prose_words": prose_words,
        "raw_words": raw_words,
        "code_blocks": code_blocks,
        "reading_minutes": reading_minutes,
        "headings": headings,
    }

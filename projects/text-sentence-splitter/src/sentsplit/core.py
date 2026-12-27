from __future__ import annotations

import re

_ABBREVIATIONS = (
    "mr.",
    "mrs.",
    "dr.",
    "ms.",
    "e.g.",
    "i.e.",
    "etc.",
    "vs.",
)
_BOUNDARY_RE = re.compile(r"(?<=[.!?])\s+")


def _is_abbreviation_end(segment: str) -> bool:
    lowered = segment.rstrip().lower()
    return any(lowered.endswith(abbr) for abbr in _ABBREVIATIONS)


def split_sentences(text: str) -> dict[str, int | float | list[str]]:
    """Split prose into sentences while preserving common abbreviations and decimals."""
    if not text or not text.strip():
        return {"count": 0, "sentences": [], "avg_words": 0.0}

    normalized = " ".join(text.split())
    parts = _BOUNDARY_RE.split(normalized)

    sentences: list[str] = []
    buffer = ""
    for part in parts:
        chunk = part.strip()
        if not chunk:
            continue
        buffer = f"{buffer} {chunk}".strip() if buffer else chunk
        if _is_abbreviation_end(buffer):
            continue
        sentences.append(buffer)
        buffer = ""

    if buffer:
        sentences.append(buffer)

    total_words = sum(len(s.split()) for s in sentences)
    avg_words = round(total_words / len(sentences), 2) if sentences else 0.0

    return {
        "count": len(sentences),
        "sentences": sentences,
        "avg_words": avg_words,
    }

from __future__ import annotations

_MINOR_WORDS = frozenset(
    {"a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for", "of"}
)


def to_title_case(text: str) -> dict[str, str | int]:
    """Convert text to title case while keeping minor interior words lowercase."""
    words = text.split()
    if not words:
        return {"output": "", "word_count": 0}

    last_idx = len(words) - 1
    out: list[str] = []
    for idx, word in enumerate(words):
        lowered = word.lower()
        if idx in (0, last_idx) or lowered not in _MINOR_WORDS:
            out.append(lowered.capitalize())
        else:
            out.append(lowered)

    return {"output": " ".join(out), "word_count": len(words)}

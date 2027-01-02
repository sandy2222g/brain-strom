"""Pure stdlib difflib similarity calculator."""

import difflib


def similarity_ratio(left: str, right: str) -> dict[str, float | bool]:
    """Compute similarity ratio between two strings using SequenceMatcher."""
    ratio = round(difflib.SequenceMatcher(None, left, right).ratio(), 6)
    return {
        "ratio": ratio,
        "percent": round(ratio * 100.0, 2),
        "equal": left == right,
    }

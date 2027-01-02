"""Pure stdlib close match finder."""

import difflib


def close_matches(
    word: str,
    candidates: list[str],
    n: int = 3,
    cutoff: float = 0.6,
) -> dict[str, list[str] | int]:
    """Return close matches for word from candidates using difflib."""
    if not word:
        raise ValueError("word must not be empty")
    if cutoff < 0.0 or cutoff > 1.0:
        raise ValueError("cutoff must be between 0.0 and 1.0")
    matches = difflib.get_close_matches(word, candidates, n=n, cutoff=cutoff)
    return {"matches": matches, "count": len(matches)}

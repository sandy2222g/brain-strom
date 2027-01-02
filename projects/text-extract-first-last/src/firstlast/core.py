from __future__ import annotations

from typing import Any


def head_tail_lines(text: str, n: int = 3) -> dict[str, Any]:
    """Return the first n (head) and last n (tail) lines of multiline text."""
    if n < 1 or n > 100:
        raise ValueError(f"n must be between 1 and 100, got {n}.")

    lines = text.splitlines() if text else []
    return {
        "head": lines[:n],
        "tail": lines[-n:] if lines else [],
        "total_lines": len(lines),
    }

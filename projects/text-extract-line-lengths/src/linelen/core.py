from __future__ import annotations

from typing import Any


def analyze_line_lengths(text: str) -> dict[str, Any]:
    """Compute line length statistics for multiline text."""
    if not text:
        return {
            "line_count": 0,
            "min_length": 0,
            "max_length": 0,
            "avg_length": 0.0,
            "lengths": [],
        }

    lengths = [len(line) for line in text.splitlines()]
    return {
        "line_count": len(lengths),
        "min_length": min(lengths),
        "max_length": max(lengths),
        "avg_length": round(sum(lengths) / len(lengths), 2),
        "lengths": lengths,
    }

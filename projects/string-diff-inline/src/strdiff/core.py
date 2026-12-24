"""Pure stdlib text diff and similarity helper."""

from __future__ import annotations

import difflib


def compute_diff(left: str, right: str, context: int = 3) -> dict:
    """Compute similarity ratio and unified diff between ``left`` and ``right``."""
    if isinstance(context, bool) or not isinstance(context, int) or context < 0:
        raise ValueError("context must be an integer >= 0")

    left_lines = left.splitlines()
    right_lines = right.splitlines()
    diff_lines = list(
        difflib.unified_diff(
            left_lines,
            right_lines,
            fromfile="left",
            tofile="right",
            n=context,
            lineterm="",
        )
    )
    added_lines = sum(
        1 for line in diff_lines if line.startswith("+") and not line.startswith("+++")
    )
    removed_lines = sum(
        1 for line in diff_lines if line.startswith("-") and not line.startswith("---")
    )
    similarity = round(difflib.SequenceMatcher(None, left, right).ratio(), 4)
    return {
        "equal": left == right,
        "similarity": similarity,
        "added_lines": added_lines,
        "removed_lines": removed_lines,
        "unified_diff": "\n".join(diff_lines),
    }

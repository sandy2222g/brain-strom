"""Pure stdlib unified diff generator."""

import difflib


def unified_diff(left: str, right: str, n: int = 3) -> dict[str, str | bool | int]:
    """Generate a unified diff between left and right text blocks."""
    if n < 0:
        raise ValueError("n must be >= 0")
    diff_lines = list(
        difflib.unified_diff(
            left.splitlines(),
            right.splitlines(),
            fromfile="left",
            tofile="right",
            lineterm="",
            n=n,
        )
    )
    diff_text = "\n".join(diff_lines)
    return {
        "diff": diff_text,
        "has_changes": bool(diff_lines),
        "lines": len(diff_lines),
    }

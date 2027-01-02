"""Pure stdlib context diff generator."""

import difflib


def context_diff(left: str, right: str, n: int = 3) -> dict[str, str | bool | int]:
    """Generate a context diff between left and right text blocks."""
    if n < 0:
        raise ValueError("n must be >= 0")
    diff_lines = list(
        difflib.context_diff(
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

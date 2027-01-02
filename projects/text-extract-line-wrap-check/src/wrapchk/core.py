from __future__ import annotations

from typing import Any


def check_line_width(text: str, max_width: int = 80) -> dict[str, Any]:
    """Check multiline text for lines exceeding max_width characters."""
    if max_width < 1:
        raise ValueError("max_width must be >= 1.")

    if not text:
        return {
            "ok": True,
            "max_width": max_width,
            "longest_line": 0,
            "violations": [],
        }

    violations: list[dict[str, int]] = []
    longest = 0

    for line_no, line in enumerate(text.splitlines(), start=1):
        length = len(line)
        if length > longest:
            longest = length
        if length > max_width:
            violations.append({"line_no": line_no, "length": length})

    return {
        "ok": len(violations) == 0,
        "max_width": max_width,
        "longest_line": longest,
        "violations": violations,
    }

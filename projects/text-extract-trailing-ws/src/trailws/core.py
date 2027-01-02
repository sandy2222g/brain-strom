from __future__ import annotations

from typing import Any


def check_trailing_whitespace(text: str) -> dict[str, Any]:
    """Find 1-based line numbers ending with spaces or tabs."""
    flagged: list[int] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        if line.endswith((" ", "\t")):
            flagged.append(line_no)

    return {
        "ok": len(flagged) == 0,
        "count": len(flagged),
        "lines": flagged,
    }

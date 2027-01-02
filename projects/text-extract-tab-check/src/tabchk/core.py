from __future__ import annotations

from typing import Any


def check_tabs(text: str) -> dict[str, Any]:
    """Find 1-based line numbers containing literal tabs and count total tabs."""
    lines_with_tabs: list[int] = []
    tab_count = 0

    for line_no, line in enumerate(text.splitlines(), start=1):
        count = line.count("\t")
        if count > 0:
            tab_count += count
            lines_with_tabs.append(line_no)

    return {
        "has_tabs": tab_count > 0,
        "tab_count": tab_count,
        "lines": lines_with_tabs,
    }

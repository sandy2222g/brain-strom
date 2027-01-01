from __future__ import annotations

from typing import Any


def _unique_ordered(text: str, ignore_case: bool) -> list[tuple[str, str]]:
    seen: set[str] = set()
    items: list[tuple[str, str]] = []
    for line in text.splitlines():
        if not line.strip():
            continue
        key = line.lower() if ignore_case else line
        if key in seen:
            continue
        seen.add(key)
        items.append((key, line))
    return items


def compare_lines(left: str, right: str, ignore_case: bool = False) -> dict[str, Any]:
    """Compare two multiline texts and return common, only_left, and only_right lines."""
    left_items = _unique_ordered(left, ignore_case)
    right_items = _unique_ordered(right, ignore_case)

    left_keys = {k for k, _ in left_items}
    right_keys = {k for k, _ in right_items}

    common = [line for k, line in left_items if k in right_keys]
    only_left = [line for k, line in left_items if k not in right_keys]
    only_right = [line for k, line in right_items if k not in left_keys]

    return {
        "common": common,
        "only_left": only_left,
        "only_right": only_right,
        "common_count": len(common),
    }

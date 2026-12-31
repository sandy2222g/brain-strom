from __future__ import annotations

import re
from typing import Any

_TODO_RE = re.compile(r"^\s*[-*]\s+\[([ xX])\]\s+(.*)$")


def extract_todos(text: str, only_open: bool = False) -> dict[str, Any]:
    """Extract Markdown checklist items with open and done counts."""
    items: list[dict[str, Any]] = []
    open_count = 0
    done_count = 0

    for line in text.splitlines():
        match = _TODO_RE.match(line)
        if not match:
            continue
        done = match.group(1).lower() == "x"
        if done:
            done_count += 1
        else:
            open_count += 1
        if only_open and done:
            continue
        items.append({"text": match.group(2).strip(), "done": done})

    return {
        "items": items,
        "total": open_count + done_count,
        "open_count": open_count,
        "done_count": done_count,
    }

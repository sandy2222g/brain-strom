"""Pure stdlib Markdown checklist summarizer."""

from __future__ import annotations

import re

_TASK_RE = re.compile(r"^\s*[-*]\s+\[([ xX])\]\s+(.*)$")


def summarize_checklist(markdown_text: str) -> dict:
    """Extract and summarize Markdown task-list items."""
    items: list[dict] = []
    open_items: list[str] = []
    done_items: list[str] = []

    for line_no, line in enumerate(markdown_text.splitlines(), start=1):
        match = _TASK_RE.match(line)
        if not match:
            continue
        is_done = match.group(1).lower() == "x"
        text = match.group(2).strip()
        items.append({"text": text, "done": is_done, "line_no": line_no})
        if is_done:
            done_items.append(text)
        else:
            open_items.append(text)

    total = len(items)
    done = len(done_items)
    open_count = len(open_items)
    percent_done = round((done / total) * 100.0, 1) if total else 0.0

    return {
        "total": total,
        "done": done,
        "open": open_count,
        "percent_done": percent_done,
        "items": items,
        "open_items": open_items,
        "done_items": done_items,
    }

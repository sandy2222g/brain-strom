from __future__ import annotations

from typing import Any


def unique_lines(
    text: str,
    ignore_case: bool = False,
    drop_blank: bool = True,
) -> dict[str, Any]:
    """Deduplicate lines preserving first-seen order."""
    if not text:
        return {
            "output": "",
            "original_count": 0,
            "unique_count": 0,
            "removed_count": 0,
        }

    raw_lines = text.splitlines()
    seen: set[str] = set()
    kept: list[str] = []

    for line in raw_lines:
        if drop_blank and not line.strip():
            continue
        key = line.lower() if ignore_case else line
        if key in seen:
            continue
        seen.add(key)
        kept.append(line)

    return {
        "output": "\n".join(kept),
        "original_count": len(raw_lines),
        "unique_count": len(kept),
        "removed_count": len(raw_lines) - len(kept),
    }

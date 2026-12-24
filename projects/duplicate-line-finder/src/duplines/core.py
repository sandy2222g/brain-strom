"""Pure stdlib duplicate line finder and deduplicator."""

from __future__ import annotations

from collections import Counter


def find_duplicates(
    text: str,
    ignore_case: bool = False,
    trim: bool = True,
    ignore_blank: bool = True,
) -> dict:
    """Find duplicate lines in ``text`` while preserving first-seen order."""
    raw_lines = text.splitlines()
    total_lines = 0
    dedup_lines: list[str] = []
    first_seen: dict[str, str] = {}
    counts: Counter[str] = Counter()

    for line in raw_lines:
        display = line.strip() if trim else line
        if ignore_blank and not display.strip():
            continue
        total_lines += 1
        key = display.lower() if ignore_case else display
        if key not in first_seen:
            first_seen[key] = display
            dedup_lines.append(display)
        counts[key] += 1

    duplicates = [
        {"line": first_seen[k], "count": c}
        for k, c in counts.items()
        if c >= 2
    ]
    duplicates.sort(key=lambda item: (-item["count"], item["line"].lower()))

    return {
        "total_lines": total_lines,
        "unique_count": len(dedup_lines),
        "duplicate_count": total_lines - len(dedup_lines),
        "deduplicated": "\n".join(dedup_lines),
        "duplicates": duplicates,
    }

"""Pure-stdlib HTTP duplicate header checker."""

from __future__ import annotations

from collections import Counter


def check_duplicate_headers(raw_headers: str) -> dict:
    """Parse HTTP header names case-insensitively and report duplicates."""
    counts: Counter[str] = Counter()
    total = 0
    for line in raw_headers.splitlines():
        if ":" not in line:
            continue
        name = line.split(":", 1)[0].strip().lower()
        if not name:
            continue
        counts[name] += 1
        total += 1

    duplicates = {name: count for name, count in counts.items() if count > 1}
    return {
        "has_duplicates": bool(duplicates),
        "duplicates": duplicates,
        "total_headers": total,
    }

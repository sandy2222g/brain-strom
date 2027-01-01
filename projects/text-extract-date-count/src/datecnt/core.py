from __future__ import annotations

import re
from collections import Counter
from datetime import date
from typing import Any

_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def count_dates(text: str) -> dict[str, Any]:
    """Extract valid YYYY-MM-DD dates and count sorted by count desc then date asc."""
    counts: Counter[str] = Counter()
    for candidate in _DATE_RE.findall(text):
        try:
            date.fromisoformat(candidate)
        except ValueError:
            continue
        counts[candidate] += 1

    items = [
        {"date": d, "count": count}
        for d, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

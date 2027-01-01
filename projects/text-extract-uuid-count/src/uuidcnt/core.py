from __future__ import annotations

import re
import uuid
from collections import Counter
from typing import Any

_UUID_RE = re.compile(
    r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"
)


def count_uuids(text: str) -> dict[str, Any]:
    """Extract canonical UUIDs, normalize to lowercase, and count sorted by frequency."""
    counts: Counter[str] = Counter()
    for candidate in _UUID_RE.findall(text):
        try:
            normalized = str(uuid.UUID(candidate))
        except ValueError:
            continue
        counts[normalized] += 1

    items = [
        {"uuid": val, "count": count}
        for val, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

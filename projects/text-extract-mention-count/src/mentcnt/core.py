from __future__ import annotations

import re
from collections import Counter
from typing import Any

_MENTION_RE = re.compile(r"(?<![A-Za-z0-9._%+-])@([A-Za-z0-9_]+)")


def count_mentions(text: str) -> dict[str, Any]:
    """Extract lowercased @mentions (ignoring emails) and count sorted by frequency."""
    counts: Counter[str] = Counter(f"@{user.lower()}" for user in _MENTION_RE.findall(text))
    items = [
        {"mention": mention, "count": count}
        for mention, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

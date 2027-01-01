from __future__ import annotations

import re
from collections import Counter
from typing import Any

_HASHTAG_RE = re.compile(r"(?:^|(?<=\s))#([A-Za-z_][A-Za-z0-9_]*)")


def count_hashtags(text: str) -> dict[str, Any]:
    """Extract lowercased #hashtags and count sorted by count desc then tag asc."""
    counts: Counter[str] = Counter(f"#{word.lower()}" for word in _HASHTAG_RE.findall(text))
    items = [
        {"tag": tag, "count": count}
        for tag, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

from __future__ import annotations

import re
from collections import Counter
from typing import Any

_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def count_emails(text: str) -> dict[str, Any]:
    """Extract lowercased emails and count occurrences sorted by count desc then email asc."""
    counts: Counter[str] = Counter(raw.lower() for raw in _EMAIL_RE.findall(text))
    items = [
        {"email": email, "count": count}
        for email, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

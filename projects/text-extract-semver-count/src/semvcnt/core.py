from __future__ import annotations

import re
from collections import Counter
from typing import Any

_SEMVER_RE = re.compile(
    r"\bv?(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?\b"
)


def count_semver(text: str) -> dict[str, Any]:
    """Extract SemVer strings and count sorted by count desc then version asc."""
    counts: Counter[str] = Counter(_SEMVER_RE.findall(text))
    items = [
        {"version": version, "count": count}
        for version, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

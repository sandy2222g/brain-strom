from __future__ import annotations

import re
from collections import Counter
from http import HTTPStatus
from typing import Any

_CODE_RE = re.compile(r"\b([1-5]\d{2})\b")
_VALID_CODES = frozenset(status.value for status in HTTPStatus)


def count_http_codes(text: str) -> dict[str, Any]:
    """Extract valid HTTP status codes and count sorted by count desc then code asc."""
    counts: Counter[int] = Counter()
    for raw in _CODE_RE.findall(text):
        code = int(raw)
        if code in _VALID_CODES:
            counts[code] += 1

    items = [
        {"code": code, "count": count}
        for code, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

from __future__ import annotations

import re
from collections import Counter
from typing import Any

_HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def _normalize(token: str) -> str:
    body = token[1:].lower()
    if len(body) == 3:
        body = "".join(ch * 2 for ch in body)
    return f"#{body}"


def count_hex_colors(text: str) -> dict[str, Any]:
    """Extract hex colors, normalize to #rrggbb, and count sorted by count desc then color asc."""
    counts: Counter[str] = Counter(_normalize(m) for m in _HEX_RE.findall(text))
    items = [
        {"color": color, "count": count}
        for color, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

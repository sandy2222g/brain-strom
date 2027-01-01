from __future__ import annotations

import re
from collections import Counter
from typing import Any

_MAC_RE = re.compile(
    r"\b(?:[0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5}"
    r"|[0-9A-Fa-f]{2}(?:-[0-9A-Fa-f]{2}){5}"
    r"|[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4})\b"
)


def _normalize(token: str) -> str:
    hex_only = re.sub(r"[:.\-]", "", token).upper()
    return ":".join(hex_only[i : i + 2] for i in range(0, 12, 2))


def count_macs(text: str) -> dict[str, Any]:
    """Extract MAC addresses, normalize to AA:BB:CC:DD:EE:FF, and count sorted by frequency."""
    counts: Counter[str] = Counter(_normalize(m) for m in _MAC_RE.findall(text))
    items = [
        {"mac": mac, "count": count}
        for mac, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

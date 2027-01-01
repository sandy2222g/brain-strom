from __future__ import annotations

import ipaddress
import re
from collections import Counter
from typing import Any

_CIDR_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}/\d{1,2}\b")


def count_cidrs(text: str) -> dict[str, Any]:
    """Extract valid IPv4 CIDR blocks and count sorted by count desc then CIDR asc."""
    counts: Counter[str] = Counter()
    for candidate in _CIDR_RE.findall(text):
        try:
            net = ipaddress.IPv4Network(candidate, strict=False)
        except (ipaddress.AddressValueError, ipaddress.NetmaskValueError, ValueError):
            continue
        counts[str(net)] += 1

    items = [
        {"cidr": cidr, "count": count}
        for cidr, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

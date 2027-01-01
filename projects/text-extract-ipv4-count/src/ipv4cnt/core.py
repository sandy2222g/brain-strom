from __future__ import annotations

import ipaddress
import re
from collections import Counter
from typing import Any

_IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


def count_ipv4(text: str) -> dict[str, Any]:
    """Extract valid IPv4 addresses and count occurrences sorted by count desc then IP asc."""
    counts: Counter[str] = Counter()
    for candidate in _IPV4_RE.findall(text):
        try:
            addr = ipaddress.IPv4Address(candidate)
        except ipaddress.AddressValueError:
            continue
        counts[str(addr)] += 1

    items = [
        {"ip": ip, "count": count}
        for ip, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

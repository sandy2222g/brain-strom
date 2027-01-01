from __future__ import annotations

import ipaddress
import re
from collections import Counter
from typing import Any

_CANDIDATE_RE = re.compile(r"[0-9A-Fa-f:]{2,}")


def count_ipv6(text: str) -> dict[str, Any]:
    """Extract valid IPv6 addresses, compress, and count sorted by count desc then IP asc."""
    counts: Counter[str] = Counter()
    for raw in _CANDIDATE_RE.findall(text):
        if ":" not in raw:
            continue
        candidate = raw.strip(".,;:") if not raw.startswith("::") else raw.rstrip(".,;")
        for attempt in (raw, candidate):
            try:
                addr = ipaddress.IPv6Address(attempt)
            except ipaddress.AddressValueError:
                continue
            counts[addr.compressed] += 1
            break

    items = [
        {"ip": ip, "count": count}
        for ip, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    ]
    return {
        "items": items,
        "total": sum(counts.values()),
        "unique": len(items),
    }

from __future__ import annotations

import ipaddress
import re
from typing import Any

_CANDIDATE_RE = re.compile(r"[0-9A-Fa-f:]{2,}")


def extract_ipv6(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract valid IPv6 addresses from text, normalizing to compressed form."""
    ips: list[str] = []
    seen: set[str] = set()

    for raw in _CANDIDATE_RE.findall(text):
        if ":" not in raw:
            continue
        candidate = raw.strip(".,;:") if not raw.startswith("::") else raw.rstrip(".,;")
        # Also allow trailing :: (unlikely except bare ::) by re-checking raw directly first.
        for attempt in (raw, candidate):
            try:
                addr = ipaddress.IPv6Address(attempt)
            except ipaddress.AddressValueError:
                continue
            normalized = addr.compressed
            if unique:
                if normalized in seen:
                    break
                seen.add(normalized)
            ips.append(normalized)
            break

    return {"ips": ips, "count": len(ips)}

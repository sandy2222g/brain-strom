from __future__ import annotations

import ipaddress
import re
from typing import Any

_IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


def extract_ipv4(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract valid IPv4 addresses from text, optionally deduplicating preserving order."""
    ips: list[str] = []
    seen: set[str] = set()
    private_count = 0

    for candidate in _IPV4_RE.findall(text):
        try:
            addr = ipaddress.IPv4Address(candidate)
        except ipaddress.AddressValueError:
            continue
        normalized = str(addr)
        if unique:
            if normalized in seen:
                continue
            seen.add(normalized)
        ips.append(normalized)
        if addr.is_private:
            private_count += 1

    return {
        "ips": ips,
        "count": len(ips),
        "private_count": private_count,
    }

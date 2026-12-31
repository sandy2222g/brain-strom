from __future__ import annotations

import ipaddress
import re
from typing import Any

_IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


def partition_ipv4(text: str) -> dict[str, Any]:
    """Extract unique valid IPv4 addresses and partition into private and public lists."""
    seen: set[str] = set()
    private: list[str] = []
    public: list[str] = []

    for candidate in _IPV4_RE.findall(text):
        try:
            addr = ipaddress.IPv4Address(candidate)
        except ipaddress.AddressValueError:
            continue
        normalized = str(addr)
        if normalized in seen:
            continue
        seen.add(normalized)
        if addr.is_private:
            private.append(normalized)
        else:
            public.append(normalized)

    return {
        "private": private,
        "public": public,
        "total": len(private) + len(public),
    }

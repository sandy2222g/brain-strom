from __future__ import annotations

import ipaddress
import re
from typing import Any

_CIDR_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}/\d{1,2}\b")


def extract_cidrs(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract valid IPv4 CIDR blocks, normalized with strict=False."""
    cidrs: list[str] = []
    seen: set[str] = set()

    for candidate in _CIDR_RE.findall(text):
        try:
            net = ipaddress.IPv4Network(candidate, strict=False)
        except (ipaddress.AddressValueError, ipaddress.NetmaskValueError, ValueError):
            continue
        normalized = str(net)
        if unique:
            if normalized in seen:
                continue
            seen.add(normalized)
        cidrs.append(normalized)

    return {"cidrs": cidrs, "count": len(cidrs)}

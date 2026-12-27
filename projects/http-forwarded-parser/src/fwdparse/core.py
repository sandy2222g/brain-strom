"""Core logic for parsing RFC 7239 HTTP Forwarded headers."""

from __future__ import annotations

import re
from typing import Any

_PAIR_RE = re.compile(r'([A-Za-z0-9!#$&+\-.^_`|~]+)\s*=\s*(?:"([^"]*)"|([^;\s,]+))')


def parse_forwarded(header: str) -> dict[str, Any]:
    """Parse an RFC 7239 Forwarded header into proxy hops."""
    if not isinstance(header, str) or not header.strip():
        msg = "Forwarded header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("forwarded:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Forwarded header must contain at least one hop."
        raise ValueError(msg)

    hops: list[dict[str, str]] = []
    for hop_raw in raw.split(","):
        segment = hop_raw.strip()
        if not segment:
            continue
        hop: dict[str, str] = {}
        for match in _PAIR_RE.finditer(segment):
            key = match.group(1).lower()
            val = match.group(2) if match.group(2) is not None else match.group(3)
            hop[key] = val
        if hop:
            hops.append(hop)

    if not hops:
        msg = "Forwarded header must contain at least one valid key=value pair."
        raise ValueError(msg)

    first = hops[0]
    return {
        "hop_count": len(hops),
        "client_ip": first.get("for"),
        "proto": first.get("proto"),
        "host": first.get("host"),
        "hops": hops,
    }

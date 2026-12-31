"""Core logic for parsing HTTP Via proxy chain headers."""

from __future__ import annotations

import re
from typing import Any

_HOP_RE = re.compile(r"^\s*(\S+)\s+(\S+)(?:\s+\(([^)]*)\))?\s*$")


def parse_via(header: str) -> dict[str, Any]:
    """Parse an HTTP Via header into structured proxy hops."""
    if not isinstance(header, str) or not header.strip():
        msg = "Via header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("via:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Via header must contain at least one hop."
        raise ValueError(msg)

    hops: list[dict[str, str | None]] = []
    for part in raw.split(","):
        segment = part.strip()
        if not segment:
            continue
        match = _HOP_RE.match(segment)
        if not match:
            msg = f"Invalid Via header hop: {segment!r}"
            raise ValueError(msg)
        hops.append(
            {
                "protocol": match.group(1),
                "received_by": match.group(2),
                "comment": match.group(3),
            }
        )

    if not hops:
        msg = "Via header must contain at least one hop."
        raise ValueError(msg)

    return {"hop_count": len(hops), "hops": hops}

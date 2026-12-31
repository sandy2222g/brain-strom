"""Core logic for parsing RFC 7838 HTTP Alt-Svc headers."""

from __future__ import annotations

import re
from typing import Any

_SVC_RE = re.compile(r'^\s*([A-Za-z0-9\-_]+)\s*=\s*"([^"]*)"(?:\s*;.*)?$')
_MA_RE = re.compile(r";\s*ma\s*=\s*(\d+)", re.IGNORECASE)


def parse_alt_svc(header: str) -> dict[str, Any]:
    """Parse an HTTP Alt-Svc header value."""
    if not isinstance(header, str) or not header.strip():
        msg = "Alt-Svc header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("alt-svc:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Alt-Svc header must contain a value."
        raise ValueError(msg)

    if raw.lower() == "clear":
        return {"clear": True, "services": [], "count": 0}

    services: list[dict[str, Any]] = []
    for part in raw.split(","):
        segment = part.strip()
        if not segment:
            continue
        match = _SVC_RE.match(segment)
        if not match:
            msg = f"Invalid Alt-Svc entry: {segment!r}"
            raise ValueError(msg)
        ma_match = _MA_RE.search(segment)
        max_age = int(ma_match.group(1)) if ma_match else None
        services.append(
            {
                "protocol": match.group(1),
                "authority": match.group(2),
                "max_age": max_age,
            }
        )

    if not services:
        msg = "Alt-Svc header must contain at least one service entry."
        raise ValueError(msg)

    return {"clear": False, "services": services, "count": len(services)}

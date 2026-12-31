from __future__ import annotations

import re
from typing import Any

_MAC_RE = re.compile(
    r"\b(?:[0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5}"
    r"|[0-9A-Fa-f]{2}(?:-[0-9A-Fa-f]{2}){5}"
    r"|[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4}\.[0-9A-Fa-f]{4})\b"
)


def _normalize(token: str) -> str:
    hex_only = re.sub(r"[:.\-]", "", token).upper()
    return ":".join(hex_only[i : i + 2] for i in range(0, 12, 2))


def extract_macs(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract MAC addresses and normalize to uppercase colon format."""
    macs: list[str] = []
    seen: set[str] = set()

    for match in _MAC_RE.findall(text):
        normalized = _normalize(match)
        if unique:
            if normalized in seen:
                continue
            seen.add(normalized)
        macs.append(normalized)

    return {"macs": macs, "count": len(macs)}

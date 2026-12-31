from __future__ import annotations

import re
from typing import Any

_SEMVER_RE = re.compile(
    r"\bv?(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?\b"
)


def extract_semver(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract semantic version strings from text, optionally deduplicating preserving order."""
    versions: list[str] = []
    seen: set[str] = set()

    for match in _SEMVER_RE.findall(text):
        if unique:
            if match in seen:
                continue
            seen.add(match)
        versions.append(match)

    return {"versions": versions, "count": len(versions)}

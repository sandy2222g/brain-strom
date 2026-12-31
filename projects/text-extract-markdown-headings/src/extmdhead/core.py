from __future__ import annotations

import re
from typing import Any

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")


def extract_headings(
    text: str,
    min_level: int = 1,
    max_level: int = 6,
) -> dict[str, Any]:
    """Extract ATX Markdown headings within [min_level, max_level]."""
    if not (1 <= min_level <= max_level <= 6):
        raise ValueError("Heading level bounds must satisfy 1 <= min_level <= max_level <= 6.")

    headings: list[dict[str, Any]] = []
    for line in text.splitlines():
        match = _HEADING_RE.match(line.lstrip())
        if not match:
            continue
        level = len(match.group(1))
        if min_level <= level <= max_level:
            headings.append({"level": level, "text": match.group(2).strip()})

    return {"headings": headings, "count": len(headings)}

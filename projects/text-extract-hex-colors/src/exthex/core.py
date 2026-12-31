from __future__ import annotations

import re
from typing import Any

_HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def _normalize(token: str) -> str:
    body = token[1:].lower()
    if len(body) == 3:
        body = "".join(ch * 2 for ch in body)
    return f"#{body}"


def extract_hex_colors(text: str, unique: bool = True) -> dict[str, Any]:
    """Extract #rgb and #rrggbb hex colors, normalizing to lowercase #rrggbb."""
    colors: list[str] = []
    seen: set[str] = set()

    for match in _HEX_RE.findall(text):
        color = _normalize(match)
        if unique:
            if color in seen:
                continue
            seen.add(color)
        colors.append(color)

    return {"colors": colors, "count": len(colors)}

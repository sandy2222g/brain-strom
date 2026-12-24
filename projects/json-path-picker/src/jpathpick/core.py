"""Pure stdlib JSON dot/bracket path picker."""

from __future__ import annotations

import re
from typing import Any

_SEGMENT_RE = re.compile(r"([^[.\]]+)|\[(-?\d+)\]")


def _parse_tokens(path: str) -> list[str | int]:
    raw = path.strip()
    if not raw:
        raise ValueError("path must not be empty")
    if raw == "$":
        return []
    raw = raw.removeprefix("$.")
    if not raw:
        raise ValueError("path must not be empty after '$.'")

    tokens: list[str | int] = []
    pos = 0
    length = len(raw)
    while pos < length:
        if raw[pos] == ".":
            pos += 1
            if pos >= length or raw[pos] == ".":
                raise ValueError(f"invalid dot syntax in path: {path!r}")
            continue
        match = _SEGMENT_RE.match(raw, pos)
        if not match:
            raise ValueError(f"invalid syntax near {raw[pos:]!r} in path: {path!r}")
        if match.group(1) is not None:
            tokens.append(match.group(1))
        else:
            tokens.append(int(match.group(2)))
        pos = match.end()
    return tokens


def _type_name(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__


def pick_path(data: Any, path: str) -> dict:
    """Resolve ``path`` against ``data`` and return value + type metadata."""
    tokens = _parse_tokens(path)
    cursor = data
    for tok in tokens:
        if isinstance(tok, str):
            if isinstance(cursor, dict) and tok in cursor:
                cursor = cursor[tok]
            else:
                return {"found": False, "value": None, "type": "none", "path": path}
        else:
            if isinstance(cursor, list) and -len(cursor) <= tok < len(cursor):
                cursor = cursor[tok]
            else:
                return {"found": False, "value": None, "type": "none", "path": path}

    return {
        "found": True,
        "value": cursor,
        "type": _type_name(cursor),
        "path": path,
    }

"""Pure stdlib TOML to JSON converter."""

from __future__ import annotations

import json
import tomllib


def _count_keys(obj: object) -> int:
    if isinstance(obj, dict):
        return len(obj) + sum(_count_keys(v) for v in obj.values())
    if isinstance(obj, list):
        return sum(_count_keys(item) for item in obj)
    return 0


def convert_toml_to_json(toml_text: str, indent: int = 2) -> dict:
    """Parse ``toml_text`` with ``tomllib`` and return formatted JSON metadata."""
    if not toml_text.strip():
        raise ValueError("toml_text must not be empty")
    if isinstance(indent, bool) or not isinstance(indent, int) or indent < 0 or indent > 8:
        raise ValueError("indent must be an integer between 0 and 8")

    try:
        parsed = tomllib.loads(toml_text)
    except tomllib.TOMLDecodeError as exc:
        raise ValueError(f"invalid TOML: {exc}") from exc

    rendered = json.dumps(parsed, indent=indent if indent > 0 else None, default=str)
    return {
        "json": rendered,
        "top_level_keys": list(parsed.keys()),
        "key_count": _count_keys(parsed),
    }

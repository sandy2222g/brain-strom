"""Core logic for recursively sorting JSON object keys."""

from __future__ import annotations

import json
from typing import Any


def _transform(value: Any, reverse: bool, drop_nulls: bool) -> tuple[Any, int]:
    """Recursively sort dictionary keys and optionally drop null values."""
    if isinstance(value, dict):
        removed = 0
        items = sorted(value.items(), key=lambda kv: kv[0], reverse=reverse)
        result: dict[str, Any] = {}
        for k, v in items:
            if drop_nulls and v is None:
                removed += 1
                continue
            transformed, sub_removed = _transform(v, reverse=reverse, drop_nulls=drop_nulls)
            result[k] = transformed
            removed += sub_removed
        return result, removed
    if isinstance(value, list):
        removed = 0
        out_list: list[Any] = []
        for item in value:
            transformed, sub_removed = _transform(item, reverse=reverse, drop_nulls=drop_nulls)
            out_list.append(transformed)
            removed += sub_removed
        return out_list, removed
    return value, 0


def sort_json_keys(
    raw_json: str,
    reverse: bool = False,
    drop_nulls: bool = False,
    indent: int = 2,
) -> dict[str, Any]:
    """Parse raw JSON, recursively sort object keys, and optionally drop nulls."""
    if isinstance(indent, bool) or not isinstance(indent, int) or indent < 0 or indent > 8:
        msg = "indent must be an integer between 0 and 8"
        raise ValueError(msg)
    try:
        parsed = json.loads(raw_json)
    except (json.JSONDecodeError, TypeError) as exc:
        msg = f"Invalid JSON: {exc}"
        raise ValueError(msg) from exc

    transformed, removed_nulls = _transform(parsed, reverse=reverse, drop_nulls=drop_nulls)
    top_level_keys = list(transformed.keys()) if isinstance(transformed, dict) else []
    output = json.dumps(transformed, indent=indent if indent > 0 else None, ensure_ascii=False)
    return {
        "output": output,
        "removed_nulls": removed_nulls,
        "top_level_keys": top_level_keys,
    }

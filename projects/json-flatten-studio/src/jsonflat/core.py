"""Pure stdlib JSON flatten and unflatten helpers."""

from __future__ import annotations

from typing import Any


def _flatten_into(obj: Any, prefix: str, sep: str, out: dict[str, Any]) -> None:
    if isinstance(obj, dict):
        if not obj:
            out[prefix] = {}
            return
        for key, value in obj.items():
            new_key = f"{prefix}{sep}{key}" if prefix else str(key)
            _flatten_into(value, new_key, sep, out)
    elif isinstance(obj, list):
        if not obj:
            out[prefix] = []
            return
        for idx, item in enumerate(obj):
            new_key = f"{prefix}{sep}{idx}" if prefix else str(idx)
            _flatten_into(item, new_key, sep, out)
    else:
        out[prefix] = obj


def flatten_json(data: Any, separator: str = ".") -> dict[str, Any]:
    """Flatten nested dicts/lists into a single-level mapping."""
    if not separator:
        raise ValueError("separator must not be empty")
    out: dict[str, Any] = {}
    if isinstance(data, dict) and not data:
        return {}
    _flatten_into(data, "", separator, out)
    return out


def unflatten_json(flat: dict[str, Any], separator: str = ".") -> dict[str, Any]:
    """Reconstruct nested dictionaries from a flat mapping."""
    if not separator:
        raise ValueError("separator must not be empty")
    if not isinstance(flat, dict):
        raise TypeError("flat must be a dict")

    result: dict[str, Any] = {}
    for compound_key, value in flat.items():
        parts = str(compound_key).split(separator)
        cursor: dict[str, Any] = result
        for part in parts[:-1]:
            if part not in cursor or not isinstance(cursor[part], dict):
                cursor[part] = {}
            cursor = cursor[part]
        cursor[parts[-1]] = value
    return result

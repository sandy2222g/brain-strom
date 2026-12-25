from __future__ import annotations

import json
from typing import Any


def list_json_paths(raw_json: str, include_arrays: bool = True) -> dict[str, Any]:
    """Parse JSON and collect all dot-notation paths and unique object keys."""
    if not isinstance(raw_json, str) or not raw_json.strip():
        raise ValueError("JSON input cannot be empty.")

    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc.msg}") from exc

    paths: list[str] = []
    seen_paths: set[str] = set()
    unique_keys: list[str] = []
    seen_keys: set[str] = set()

    def add_path(path: str) -> None:
        if path and path not in seen_paths:
            seen_paths.add(path)
            paths.append(path)

    def walk(node: Any, prefix: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                if key not in seen_keys:
                    seen_keys.add(key)
                    unique_keys.append(key)
                next_path = f"{prefix}.{key}" if prefix else key
                add_path(next_path)
                walk(value, next_path)
        elif isinstance(node, list) and include_arrays:
            arr_path = f"{prefix}[]" if prefix else "[]"
            for item in node:
                if isinstance(item, (dict, list)):
                    walk(item, arr_path)
                else:
                    add_path(arr_path)

    walk(data, "")

    return {
        "paths": paths,
        "unique_keys": unique_keys,
        "path_count": len(paths),
    }

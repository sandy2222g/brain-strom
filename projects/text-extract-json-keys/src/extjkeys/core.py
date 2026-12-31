from __future__ import annotations

import json
from typing import Any


def extract_keys(raw_json: str, unique: bool = True) -> dict[str, Any]:
    """Parse JSON and recursively extract all object keys."""
    if not isinstance(raw_json, str) or not raw_json.strip():
        raise ValueError("JSON input cannot be empty.")

    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc.msg}") from exc

    keys: list[str] = []
    seen: set[str] = set()

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            for k, v in node.items():
                if unique:
                    if k not in seen:
                        seen.add(k)
                        keys.append(k)
                else:
                    keys.append(k)
                walk(v)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(data)
    return {"keys": keys, "count": len(keys)}

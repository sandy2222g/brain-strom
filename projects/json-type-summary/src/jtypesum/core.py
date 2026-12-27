from __future__ import annotations

import json
from typing import Any

_TYPE_KEYS = ("object", "array", "string", "integer", "float", "boolean", "null")


def _json_type(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "float"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__


def summarize_types(raw_json: str) -> dict[str, Any]:
    """Parse JSON and count nodes by type along with max_depth and total_nodes."""
    if not isinstance(raw_json, str) or not raw_json.strip():
        raise ValueError("JSON input cannot be empty.")

    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc.msg}") from exc

    counts: dict[str, int] = dict.fromkeys(_TYPE_KEYS, 0)
    max_depth = 0
    total_nodes = 0

    def walk(node: Any, depth: int) -> None:
        nonlocal max_depth, total_nodes
        total_nodes += 1
        if depth > max_depth:
            max_depth = depth
        node_type = _json_type(node)
        counts[node_type] = counts.get(node_type, 0) + 1
        if isinstance(node, dict):
            for v in node.values():
                walk(v, depth + 1)
        elif isinstance(node, list):
            for item in node:
                walk(item, depth + 1)

    walk(data, 1)

    return {
        "root_type": _json_type(data),
        "max_depth": max_depth,
        "total_nodes": total_nodes,
        "counts": counts,
    }

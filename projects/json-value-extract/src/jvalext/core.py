from __future__ import annotations

from typing import Any


def extract_values(data: Any, key: str) -> dict[str, Any]:
    """Recursively extract all values matching key across nested dicts and lists."""
    if not isinstance(key, str) or not key.strip():
        raise ValueError("Key cannot be empty.")

    target = key.strip()
    values: list[Any] = []

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            for k, v in node.items():
                if k == target:
                    values.append(v)
                walk(v)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(data)
    return {"key": target, "count": len(values), "values": values}

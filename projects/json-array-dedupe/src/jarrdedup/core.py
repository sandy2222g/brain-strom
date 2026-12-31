from __future__ import annotations

import json
from typing import Any


def dedupe_array(items: list[Any], key: str | None = None) -> dict[str, Any]:
    """Deduplicate a JSON array preserving first-seen order."""
    if not isinstance(items, list):
        raise ValueError("items must be a list.")

    seen: set[str] = set()
    result: list[Any] = []

    for item in items:
        if key is not None and key != "":
            if isinstance(item, dict):
                marker = json.dumps(item.get(key), sort_keys=True, ensure_ascii=False)
            else:
                marker = json.dumps(item, sort_keys=True, ensure_ascii=False)
        else:
            marker = json.dumps(item, sort_keys=True, ensure_ascii=False)

        if marker not in seen:
            seen.add(marker)
            result.append(item)

    return {
        "result": result,
        "original_count": len(items),
        "unique_count": len(result),
        "removed_count": len(items) - len(result),
    }

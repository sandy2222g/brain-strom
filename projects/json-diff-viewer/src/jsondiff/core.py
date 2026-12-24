"""Pure stdlib recursive JSON diff helper."""

from __future__ import annotations

from typing import Any


def _walk(
    left: Any,
    right: Any,
    path: str,
    added: list[dict],
    removed: list[dict],
    changed: list[dict],
) -> None:
    if isinstance(left, bool) != isinstance(right, bool):
        changed.append({"path": path, "left": left, "right": right})
        return

    if isinstance(left, dict) and isinstance(right, dict):
        for key in sorted(set(left) | set(right)):
            child_path = f"{path}.{key}"
            if key not in left:
                added.append({"path": child_path, "value": right[key]})
            elif key not in right:
                removed.append({"path": child_path, "value": left[key]})
            else:
                _walk(left[key], right[key], child_path, added, removed, changed)
        return

    if isinstance(left, list) and isinstance(right, list):
        max_len = max(len(left), len(right))
        for idx in range(max_len):
            child_path = f"{path}[{idx}]"
            if idx >= len(left):
                added.append({"path": child_path, "value": right[idx]})
            elif idx >= len(right):
                removed.append({"path": child_path, "value": left[idx]})
            else:
                _walk(left[idx], right[idx], child_path, added, removed, changed)
        return

    if type(left) is not type(right) or left != right:
        changed.append({"path": path, "left": left, "right": right})


def diff_json(left: Any, right: Any, path: str = "$") -> dict:
    """Recursively diff ``left`` and ``right`` JSON values."""
    added: list[dict] = []
    removed: list[dict] = []
    changed: list[dict] = []
    _walk(left, right, path, added, removed, changed)
    return {
        "equal": not (added or removed or changed),
        "added": added,
        "removed": removed,
        "changed": changed,
        "summary": {
            "added": len(added),
            "removed": len(removed),
            "changed": len(changed),
        },
    }

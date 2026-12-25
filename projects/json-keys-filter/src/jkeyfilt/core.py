from __future__ import annotations

from typing import Any


def filter_keys(
    data: dict[str, Any],
    keys: list[str],
    mode: str = "include",
) -> dict[str, Any]:
    """Include or exclude specified top-level keys from a JSON object."""
    if mode not in {"include", "exclude"}:
        raise ValueError(f"Unsupported mode: {mode!r}. Expected 'include' or 'exclude'.")

    key_set = set(keys)
    if mode == "include":
        result = {k: v for k, v in data.items() if k in key_set}
    else:
        result = {k: v for k, v in data.items() if k not in key_set}

    kept = len(result)
    removed = len(data) - kept
    return {"result": result, "kept": kept, "removed": removed}

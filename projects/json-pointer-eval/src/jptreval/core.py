"""Core logic for evaluating RFC 6901 JSON Pointers."""

from __future__ import annotations

from typing import Any


def _json_type(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__


def eval_pointer(data: Any, pointer: str) -> dict[str, Any]:
    """Evaluate an RFC 6901 JSON Pointer against data."""
    if not isinstance(pointer, str):
        msg = "pointer must be a string."
        raise TypeError(msg)
    if pointer == "":
        return {"found": True, "value": data, "type": _json_type(data), "tokens": []}
    if not pointer.startswith("/"):
        msg = "Non-empty JSON Pointer must start with '/'."
        raise ValueError(msg)

    raw_tokens = pointer.split("/")[1:]
    tokens = [tok.replace("~1", "/").replace("~0", "~") for tok in raw_tokens]

    current: Any = data
    for tok in tokens:
        if isinstance(current, dict):
            if tok not in current:
                return {"found": False, "value": None, "type": "missing", "tokens": tokens}
            current = current[tok]
        elif isinstance(current, list):
            if not tok.isdigit() or (len(tok) > 1 and tok.startswith("0")):
                return {"found": False, "value": None, "type": "missing", "tokens": tokens}
            idx = int(tok)
            if idx >= len(current):
                return {"found": False, "value": None, "type": "missing", "tokens": tokens}
            current = current[idx]
        else:
            return {"found": False, "value": None, "type": "missing", "tokens": tokens}

    return {"found": True, "value": current, "type": _json_type(current), "tokens": tokens}

"""Pure stdlib JSON pretty-printer and minifier."""

from __future__ import annotations

import json

_VALID_MODES = {"pretty", "minify"}


def format_json(
    raw_text: str,
    mode: str = "pretty",
    indent: int = 2,
    sort_keys: bool = False,
) -> dict:
    """Validate and pretty-print or minify JSON text."""
    if mode not in _VALID_MODES:
        raise ValueError(f"mode must be one of {sorted(_VALID_MODES)}")
    if isinstance(indent, bool) or not isinstance(indent, int) or indent < 0 or indent > 8:
        raise ValueError("indent must be an integer between 0 and 8")
    if not raw_text.strip():
        raise ValueError("raw_text must not be empty")

    try:
        parsed = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON: {exc}") from exc

    if mode == "minify":
        output = json.dumps(parsed, separators=(",", ":"), sort_keys=sort_keys)
    else:
        output = json.dumps(parsed, indent=indent if indent > 0 else None, sort_keys=sort_keys)

    return {
        "output": output,
        "input_bytes": len(raw_text.encode()),
        "output_bytes": len(output.encode()),
        "top_level_type": type(parsed).__name__,
    }

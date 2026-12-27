"""Core logic for escaping strings for JSON."""

from __future__ import annotations

import json
from typing import Any


def escape_json_string(
    text: str,
    include_quotes: bool = True,
    ensure_ascii: bool = False,
) -> dict[str, Any]:
    """Escape a raw string into a JSON-safe string representation."""
    encoded = json.dumps(text, ensure_ascii=ensure_ascii)
    output = encoded if include_quotes else encoded[1:-1]
    return {
        "output": output,
        "input_chars": len(text),
        "output_chars": len(output),
    }

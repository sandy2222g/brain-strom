from __future__ import annotations

import json


def unescape_json_string(raw: str) -> dict[str, str | int]:
    """Decode a JSON-escaped string (with or without surrounding double quotes)."""
    if not isinstance(raw, str):
        raise ValueError("Input must be a string.")

    stripped = raw.strip()
    if len(stripped) >= 2 and stripped[0] == '"' and stripped[-1] == '"':
        candidate = stripped
    else:
        candidate = f'"{raw}"'

    try:
        decoded = json.loads(candidate)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON escape sequence: {exc.msg}") from exc

    if not isinstance(decoded, str):
        raise ValueError("Input did not decode to a string.")

    line_count = len(decoded.splitlines()) if decoded else 0
    return {
        "output": decoded,
        "input_chars": len(raw),
        "output_chars": len(decoded),
        "line_count": line_count,
    }

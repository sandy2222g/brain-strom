"""Pure stdlib converter for a practical YAML subset to JSON."""

from __future__ import annotations

import json
from typing import Any


def _strip_comment(line: str) -> str:
    in_quote: str | None = None
    for idx, ch in enumerate(line):
        if ch in {"'", '"'} and (idx == 0 or line[idx - 1] != "\\"):
            in_quote = None if in_quote == ch else (ch if in_quote is None else in_quote)
        elif ch == "#" and in_quote is None:
            return line[:idx].rstrip()
    return line.rstrip()


def _parse_scalar(raw: str) -> Any:
    val = raw.strip()
    if len(val) >= 2 and val[0] == val[-1] and val[0] in {"'", '"'}:
        return val[1:-1]
    lower = val.lower()
    if lower == "true":
        return True
    if lower == "false":
        return False
    if lower in {"null", "none", "~"}:
        return None
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        return [] if not inner else [_parse_scalar(item) for item in inner.split(",")]
    try:
        return int(val)
    except ValueError:
        pass
    try:
        return float(val)
    except ValueError:
        return val


def _parse_block(lines: list[tuple[int, str]], start: int, base_indent: int) -> tuple[Any, int]:
    if lines[start][1].startswith("- "):
        items: list[Any] = []
        idx = start
        while idx < len(lines):
            indent, content = lines[idx]
            if indent < base_indent:
                break
            if indent > base_indent or not content.startswith("- "):
                raise ValueError(f"malformed list item: {content!r}")
            items.append(_parse_scalar(content[2:]))
            idx += 1
        return items, idx

    mapping: dict[str, Any] = {}
    idx = start
    while idx < len(lines):
        indent, content = lines[idx]
        if indent < base_indent:
            break
        if indent > base_indent:
            raise ValueError(f"unexpected indentation near: {content!r}")
        if ":" not in content:
            raise ValueError(f"expected 'key: value' line, got: {content!r}")
        key, raw_val = content.split(":", 1)
        key = key.strip()
        if not key:
            raise ValueError(f"empty key in line: {content!r}")
        raw_val = raw_val.strip()
        idx += 1
        if raw_val == "":
            if idx < len(lines) and lines[idx][0] > base_indent:
                child, idx = _parse_block(lines, idx, lines[idx][0])
                mapping[key] = child
            else:
                mapping[key] = None
        else:
            mapping[key] = _parse_scalar(raw_val)
    return mapping, idx


def yaml_to_json(yaml_text: str, indent: int = 2) -> dict:
    """Parse a practical YAML subset and return formatted JSON output."""
    if isinstance(indent, bool) or not isinstance(indent, int) or indent < 0 or indent > 8:
        raise ValueError("indent must be an integer between 0 and 8")

    prepared: list[tuple[int, str]] = []
    for raw_line in yaml_text.splitlines():
        cleaned = _strip_comment(raw_line)
        if not cleaned.strip():
            continue
        leading = len(cleaned) - len(cleaned.lstrip(" "))
        prepared.append((leading, cleaned.strip()))

    if not prepared:
        raise ValueError("yaml_text must not be empty")

    data, next_idx = _parse_block(prepared, 0, prepared[0][0])
    if next_idx != len(prepared):
        raise ValueError("unexpected trailing content in YAML document")

    rendered = json.dumps(data, indent=indent if indent > 0 else None)
    return {
        "json": rendered,
        "data": data,
        "top_level_type": type(data).__name__,
    }

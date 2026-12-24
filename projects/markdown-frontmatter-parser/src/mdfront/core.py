"""Pure stdlib Markdown frontmatter parser."""

from __future__ import annotations

from typing import Any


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
        if not inner:
            return []
        return [_parse_scalar(item) for item in inner.split(",")]
    try:
        return int(val)
    except ValueError:
        pass
    try:
        return float(val)
    except ValueError:
        return val


def parse_frontmatter(text: str) -> dict:
    """Split optional ``---`` frontmatter metadata from a Markdown document."""
    if not (text.startswith("---\n") or text.startswith("---\r\n")):
        return {
            "has_frontmatter": False,
            "metadata": {},
            "body": text,
            "keys": [],
        }

    lines = text.splitlines()
    closing_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            closing_idx = idx
            break

    if closing_idx is None:
        raise ValueError("unclosed frontmatter block")

    metadata: dict[str, Any] = {}
    for line in lines[1:closing_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in stripped:
            continue
        key, raw_value = stripped.split(":", 1)
        key = key.strip()
        if key:
            metadata[key] = _parse_scalar(raw_value)

    body = "\n".join(lines[closing_idx + 1 :])
    return {
        "has_frontmatter": True,
        "metadata": metadata,
        "body": body,
        "keys": list(metadata.keys()),
    }

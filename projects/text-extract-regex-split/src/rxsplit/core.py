"""Pure stdlib regex splitter."""

import re


def regex_split(
    text: str,
    pattern: str,
    maxsplit: int = 0,
) -> dict[str, list[str] | int]:
    """Split text using a regular expression."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    if maxsplit < 0:
        raise ValueError("maxsplit must be >= 0")
    try:
        compiled = re.compile(pattern)
    except re.error as exc:
        raise ValueError(f"invalid regex pattern: {exc}") from exc

    parts = compiled.split(text, maxsplit=maxsplit)
    return {"parts": parts, "count": len(parts)}

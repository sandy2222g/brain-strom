from __future__ import annotations

import re

_VALID_MODES = frozenset({"contains", "startswith", "endswith", "regex"})


def filter_lines(
    text: str,
    pattern: str,
    mode: str = "contains",
    invert: bool = False,
    ignore_case: bool = True,
) -> dict[str, str | int]:
    """Filter lines from text using contains, startswith, endswith, or regex matching."""
    if mode not in _VALID_MODES:
        raise ValueError(
            f"Unsupported mode: {mode!r}. Expected one of: {', '.join(sorted(_VALID_MODES))}."
        )

    lines = text.splitlines() if text else []
    if not lines:
        return {"output": "", "matched_count": 0, "total_lines": 0}

    compiled: re.Pattern[str] | None = None
    if mode == "regex":
        flags = re.IGNORECASE if ignore_case else 0
        try:
            compiled = re.compile(pattern, flags)
        except re.error as exc:
            raise ValueError(f"Invalid regex pattern: {exc}") from exc

    needle = pattern.lower() if ignore_case else pattern
    matched: list[str] = []

    for line in lines:
        haystack = line.lower() if ignore_case else line
        if mode == "contains":
            is_match = needle in haystack
        elif mode == "startswith":
            is_match = haystack.startswith(needle)
        elif mode == "endswith":
            is_match = haystack.endswith(needle)
        else:
            assert compiled is not None
            is_match = compiled.search(line) is not None

        if invert:
            is_match = not is_match
        if is_match:
            matched.append(line)

    return {
        "output": "\n".join(matched),
        "matched_count": len(matched),
        "total_lines": len(lines),
    }

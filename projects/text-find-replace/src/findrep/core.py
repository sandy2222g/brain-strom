from __future__ import annotations

import re


def find_replace(
    text: str,
    find: str,
    replace: str = "",
    ignore_case: bool = False,
    whole_word: bool = False,
) -> dict[str, str | int]:
    """Find and replace literal text with optional case-insensitive and whole-word matching."""
    if not find:
        raise ValueError("Search term 'find' cannot be empty.")

    pattern = re.escape(find)
    if whole_word:
        pattern = rf"\b{pattern}\b"

    flags = re.IGNORECASE if ignore_case else 0
    compiled = re.compile(pattern, flags)
    output, count = compiled.subn(lambda _: replace, text)
    return {"output": output, "count": count}

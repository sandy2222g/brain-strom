from __future__ import annotations

import re
from typing import Any

_HASHTAG_RE = re.compile(r"(?:^|(?<=\s))#([A-Za-z_][A-Za-z0-9_]*)")


def extract_hashtags(
    text: str,
    lowercase: bool = False,
    unique: bool = True,
) -> dict[str, Any]:
    """Extract #hashtag tokens from text, ignoring numeric-only tags and URL fragments."""
    tags: list[str] = []
    seen: set[str] = set()

    for word in _HASHTAG_RE.findall(text):
        tag = f"#{word.lower()}" if lowercase else f"#{word}"
        if unique:
            key = tag.lower()
            if key in seen:
                continue
            seen.add(key)
        tags.append(tag)

    return {"tags": tags, "count": len(tags)}

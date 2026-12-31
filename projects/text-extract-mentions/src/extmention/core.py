from __future__ import annotations

import re
from typing import Any

_MENTION_RE = re.compile(r"(?<![A-Za-z0-9._%+-])@([A-Za-z0-9_]+)")


def extract_mentions(
    text: str,
    lowercase: bool = False,
    unique: bool = True,
) -> dict[str, Any]:
    """Extract @username mentions from text while ignoring email addresses."""
    mentions: list[str] = []
    seen: set[str] = set()

    for user in _MENTION_RE.findall(text):
        mention = f"@{user.lower()}" if lowercase else f"@{user}"
        if unique:
            key = mention.lower()
            if key in seen:
                continue
            seen.add(key)
        mentions.append(mention)

    return {"mentions": mentions, "count": len(mentions)}

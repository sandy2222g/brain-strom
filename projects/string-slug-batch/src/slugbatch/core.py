"""Core logic for batch slugification with collision handling."""

from __future__ import annotations

import re
import unicodedata
from typing import Any


def _slugify_one(text: str, separator: str) -> str:
    normalized = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    lowered = normalized.lower()
    slug = re.sub(r"[^a-z0-9]+", separator, lowered)
    return slug.strip(separator)


def batch_slugify(
    lines: list[str],
    separator: str = "-",
    dedupe: bool = True,
) -> dict[str, Any]:
    """Convert a list of strings to slugs, optionally deduplicating collisions."""
    if not isinstance(separator, str) or not separator:
        msg = "separator must be a non-empty string."
        raise ValueError(msg)

    items: list[dict[str, str]] = []
    seen: dict[str, int] = {}
    collisions = 0

    for raw in lines:
        if not raw.strip():
            continue
        base = _slugify_one(raw, separator)
        if dedupe and base:
            count = seen.get(base, 0) + 1
            seen[base] = count
            if count > 1:
                collisions += 1
                slug = f"{base}{separator}{count}"
                while slug in seen:
                    count += 1
                    slug = f"{base}{separator}{count}"
                seen[slug] = 1
            else:
                slug = base
        else:
            slug = base
        items.append({"input": raw, "slug": slug})

    return {
        "count": len(items),
        "collisions": collisions,
        "items": items,
        "output": "\n".join(item["slug"] for item in items),
    }

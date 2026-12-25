from __future__ import annotations

import re

_LEADING_HASH_RE = re.compile(r"^\s*#+\s*")
_PUNCT_RE = re.compile(r"[^\w\s-]")
_SPACE_RE = re.compile(r"\s+")


def _base_slug(heading: str) -> str:
    lowered = heading.lower()
    cleaned = _PUNCT_RE.sub("", lowered).strip()
    return _SPACE_RE.sub("-", cleaned)


def slugify_headings(text: str) -> dict[str, list[dict[str, str]] | int]:
    """Convert multiline Markdown headings into unique GitHub-style slugs and anchors."""
    if not text or not text.strip():
        return {"items": [], "count": 0}

    counts: dict[str, int] = {}
    items: list[dict[str, str]] = []

    for line in text.splitlines():
        if not line.strip():
            continue
        heading = _LEADING_HASH_RE.sub("", line).strip()
        if not heading:
            continue
        base = _base_slug(heading)
        seen = counts.get(base, 0)
        slug = base if seen == 0 else f"{base}-{seen}"
        counts[base] = seen + 1
        items.append({"heading": heading, "slug": slug, "anchor": f"#{slug}"})

    return {"items": items, "count": len(items)}

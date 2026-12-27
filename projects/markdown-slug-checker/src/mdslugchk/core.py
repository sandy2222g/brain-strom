"""Pure stdlib Markdown internal anchor link checker."""

from __future__ import annotations

import re

_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_ANCHOR_LINK_RE = re.compile(r"\[[^\]]*\]\(#([^)\s]+)\)")


def _slugify(text: str) -> str:
    lowered = text.lower().strip()
    cleaned = re.sub(r"[^a-z0-9\s-]", "", lowered)
    return re.sub(r"[\s-]+", "-", cleaned).strip("-")


def check_anchors(markdown_text: str) -> dict:
    """Validate ``[text](#slug)`` links against heading anchors in ``markdown_text``."""
    headings: list[str] = []
    seen: dict[str, int] = {}
    anchor_links: list[str] = []
    in_fence = False
    fence_marker = ""

    for line in markdown_text.splitlines():
        fence_match = _FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
                fence_marker = ""
            continue
        if in_fence:
            continue

        heading_match = _HEADING_RE.match(line)
        if heading_match:
            base = _slugify(heading_match.group(2))
            if base in seen:
                seen[base] += 1
                slug = f"{base}-{seen[base]}"
            else:
                seen[base] = 0
                slug = base
            headings.append(slug)

        for target in _ANCHOR_LINK_RE.findall(line):
            anchor_links.append(target.strip().lower())

    heading_set = set(headings)
    unique_links = sorted(set(anchor_links))
    broken = sorted(slug for slug in unique_links if slug not in heading_set)
    return {
        "valid": not broken,
        "headings": headings,
        "anchor_links": unique_links,
        "broken_links": broken,
    }

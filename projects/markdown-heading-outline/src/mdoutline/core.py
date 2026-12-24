"""Pure stdlib Markdown heading outline and TOC generator."""

from __future__ import annotations

import re

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def _slugify(text: str) -> str:
    lowered = text.lower().strip()
    cleaned = re.sub(r"[^a-z0-9\s-]", "", lowered)
    return re.sub(r"[\s-]+", "-", cleaned).strip("-")


def extract_outline(markdown_text: str) -> dict:
    """Extract ATX headings and generate a deduplicated Markdown TOC."""
    headings: list[dict] = []
    seen: dict[str, int] = {}
    in_fence = False
    fence_marker = ""

    for line_no, raw_line in enumerate(markdown_text.splitlines(), start=1):
        fence_match = _FENCE_RE.match(raw_line)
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

        match = _HEADING_RE.match(raw_line)
        if not match:
            continue
        level = len(match.group(1))
        text = match.group(2).strip()
        base_anchor = _slugify(text)
        if base_anchor in seen:
            seen[base_anchor] += 1
            anchor = f"{base_anchor}-{seen[base_anchor]}"
        else:
            seen[base_anchor] = 0
            anchor = base_anchor

        headings.append(
            {
                "level": level,
                "text": text,
                "anchor": anchor,
                "line_no": line_no,
            }
        )

    min_level = min((h["level"] for h in headings), default=1)
    toc_lines = [
        f"{'  ' * (h['level'] - min_level)}- [{h['text']}](#{h['anchor']})"
        for h in headings
    ]
    return {
        "count": len(headings),
        "headings": headings,
        "toc_markdown": "\n".join(toc_lines),
    }

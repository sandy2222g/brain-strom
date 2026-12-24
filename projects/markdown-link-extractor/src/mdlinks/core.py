"""Pure stdlib Markdown link and image extractor."""

from __future__ import annotations

import re
from collections import Counter

_INLINE_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")
_BARE_URL_RE = re.compile(r"https?://[^\s<>)\]]+")


def _classify(url: str) -> str:
    lower = url.lower()
    if lower.startswith(("http://", "https://")):
        return "external"
    if lower.startswith("#"):
        return "anchor"
    if lower.startswith("mailto:"):
        return "mailto"
    return "relative"


def extract_links(markdown_text: str) -> dict:
    """Extract inline links, inline images, and bare URLs from ``markdown_text``."""
    links: list[dict[str, str]] = []
    images: list[dict[str, str]] = []
    inline_spans: list[tuple[int, int]] = []

    for match in _INLINE_RE.finditer(markdown_text):
        is_image = match.group(1) == "!"
        text = match.group(2).strip()
        url = match.group(3).strip()
        entry = {"text": text, "url": url, "kind": _classify(url)}
        inline_spans.append(match.span())
        if is_image:
            images.append(entry)
        else:
            links.append(entry)

    def _inside_inline(pos: int) -> bool:
        return any(start <= pos < end for start, end in inline_spans)

    for match in _BARE_URL_RE.finditer(markdown_text):
        if _inside_inline(match.start()):
            continue
        url = match.group(0).rstrip(".,;:")
        links.append({"text": url, "url": url, "kind": "external"})

    all_items = links + images
    url_counts = Counter(item["url"] for item in all_items)
    duplicates = sorted(url for url, count in url_counts.items() if count >= 2)
    counts_by_kind = dict(Counter(item["kind"] for item in all_items))

    return {
        "total": len(all_items),
        "links": links,
        "images": images,
        "duplicates": duplicates,
        "counts_by_kind": counts_by_kind,
    }

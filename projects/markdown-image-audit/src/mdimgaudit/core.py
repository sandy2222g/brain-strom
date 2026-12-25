from __future__ import annotations

import re
from typing import Any

_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")
_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def _strip_fenced_code_blocks(markdown_text: str) -> str:
    kept: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in markdown_text.splitlines():
        match = _FENCE_RE.match(line)
        if match:
            marker = match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                continue
            if marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
                fence_char = ""
                fence_len = 0
                continue
        if not in_fence:
            kept.append(line)

    return "\n".join(kept)


def _classify_url(url: str) -> str:
    if not url:
        return "empty"
    lowered = url.lower()
    if lowered.startswith(("http://", "https://", "//")):
        return "external"
    if lowered.startswith("data:"):
        return "data"
    return "relative"


def audit_images(markdown_text: str) -> dict[str, Any]:
    """Audit inline Markdown images while ignoring fenced code blocks."""
    cleaned = _strip_fenced_code_blocks(markdown_text)

    images: list[dict[str, Any]] = []
    missing_alt_count = 0
    empty_url_count = 0
    external_count = 0
    relative_count = 0

    for match in _IMAGE_RE.finditer(cleaned):
        alt = match.group(1)
        url = match.group(2).strip()
        issues: list[str] = []

        if not alt.strip():
            issues.append("missing_alt")
            missing_alt_count += 1
        if not url:
            issues.append("empty_url")
            empty_url_count += 1

        kind = _classify_url(url)
        if kind == "external":
            external_count += 1
        elif kind == "relative":
            relative_count += 1

        images.append(
            {
                "alt": alt,
                "url": url,
                "kind": kind,
                "issues": issues,
            }
        )

    return {
        "total": len(images),
        "images": images,
        "missing_alt_count": missing_alt_count,
        "empty_url_count": empty_url_count,
        "external_count": external_count,
        "relative_count": relative_count,
    }

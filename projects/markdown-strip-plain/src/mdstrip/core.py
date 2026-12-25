"""Core logic for stripping Markdown formatting to plain text."""

from __future__ import annotations

import re
from typing import Any

_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\([^)]*\)")
_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]*\)")
_HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+", re.MULTILINE)
_BLOCKQUOTE_RE = re.compile(r"^\s*>\s?", re.MULTILINE)
_LIST_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+", re.MULTILINE)
_CODE_FENCE_RE = re.compile(r"```[^\n]*\n?([\s\S]*?)```")
_INLINE_CODE_RE = re.compile(r"`([^`]+)`")
_BOLD_ITALIC_RE = re.compile(r"(\*\*|__|\*|_|~~)(.+?)\1")


def strip_markdown(markdown_text: str) -> dict[str, Any]:
    """Convert Markdown text to plain text by removing common formatting syntax."""
    original_chars = len(markdown_text)
    text = _CODE_FENCE_RE.sub(r"\1", markdown_text)
    text = _IMAGE_RE.sub(r"\1", text)
    text = _LINK_RE.sub(r"\1", text)
    text = _HEADING_RE.sub("", text)
    text = _BLOCKQUOTE_RE.sub("", text)
    text = _LIST_RE.sub("", text)
    text = _INLINE_CODE_RE.sub(r"\1", text)
    for _ in range(3):
        updated = _BOLD_ITALIC_RE.sub(r"\2", text)
        if updated == text:
            break
        text = updated
    plain_text = "\n".join(line.rstrip() for line in text.splitlines()).strip()
    plain_chars = len(plain_text)
    reduction_pct = (
        round(((original_chars - plain_chars) / original_chars) * 100, 1)
        if original_chars > 0
        else 0.0
    )
    return {
        "plain_text": plain_text,
        "original_chars": original_chars,
        "plain_chars": plain_chars,
        "reduction_pct": reduction_pct,
    }

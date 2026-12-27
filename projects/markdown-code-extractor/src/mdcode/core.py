"""Pure stdlib Markdown fenced code block extractor."""

from __future__ import annotations

import re

_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})\s*(.*)$")


def extract_code_blocks(markdown_text: str, language: str = "") -> dict:
    """Extract fenced code blocks from ``markdown_text`` with optional language filter."""
    lang_filter = language.strip().lower()
    blocks: list[dict] = []
    languages: set[str] = set()

    in_fence = False
    fence_char = ""
    fence_len = 0
    current_lang = ""
    current_lines: list[str] = []
    start_line = 0

    for line_no, raw_line in enumerate(markdown_text.splitlines(), start=1):
        match = _FENCE_RE.match(raw_line)
        if not in_fence:
            if match:
                fence = match.group(1)
                info = match.group(2).strip()
                in_fence = True
                fence_char = fence[0]
                fence_len = len(fence)
                current_lang = info.split()[0].lower() if info else "text"
                current_lines = []
                start_line = line_no
            continue

        if match and match.group(1)[0] == fence_char and len(match.group(1)) >= fence_len and not match.group(2).strip():
            languages.add(current_lang)
            if not lang_filter or current_lang == lang_filter:
                blocks.append(
                    {
                        "index": len(blocks) + 1,
                        "language": current_lang,
                        "code": "\n".join(current_lines),
                        "lines": len(current_lines),
                        "start_line": start_line,
                    }
                )
            in_fence = False
            fence_char = ""
            fence_len = 0
            current_lang = ""
            current_lines = []
        else:
            current_lines.append(raw_line)

    return {
        "count": len(blocks),
        "languages": sorted(languages),
        "blocks": blocks,
    }

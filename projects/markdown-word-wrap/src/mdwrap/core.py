from __future__ import annotations

import re
import textwrap

_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def wrap_markdown(markdown_text: str, width: int = 80) -> dict[str, str | int]:
    """Wrap Markdown prose paragraphs while leaving headings, code fences, and tables unwrapped."""
    if width < 10 or width > 200:
        raise ValueError(f"Width must be between 10 and 200, got {width}.")

    if not markdown_text:
        return {"output": "", "width": width, "lines": 0}

    output_lines: list[str] = []
    paragraph: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    def flush_paragraph() -> None:
        if paragraph:
            joined = " ".join(part.strip() for part in paragraph)
            output_lines.extend(textwrap.fill(joined, width=width).splitlines())
            paragraph.clear()

    for line in markdown_text.splitlines():
        fence_match = _FENCE_RE.match(line)
        if fence_match:
            flush_paragraph()
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
                fence_char = ""
                fence_len = 0
            output_lines.append(line)
            continue

        if in_fence:
            output_lines.append(line)
            continue

        stripped = line.lstrip()
        if not stripped:
            flush_paragraph()
            output_lines.append("")
            continue

        if stripped.startswith("#") or stripped.startswith("|"):
            flush_paragraph()
            output_lines.append(line)
            continue

        paragraph.append(line)

    flush_paragraph()

    output = "\n".join(output_lines)
    return {
        "output": output,
        "width": width,
        "lines": len(output_lines),
    }

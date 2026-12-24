"""Pure stdlib multi-paragraph word wrapper."""

from __future__ import annotations

import re
import textwrap


def wrap_text(
    text: str,
    width: int = 80,
    prefix: str = "",
    break_long_words: bool = False,
) -> dict:
    """Wrap each paragraph of ``text`` independently to ``width`` columns."""
    if isinstance(width, bool) or not isinstance(width, int) or width < 1 or width > 1000:
        raise ValueError("width must be an integer between 1 and 1000")

    if not text.strip():
        return {"output": "", "lines": 0, "max_line_length": 0, "width": width}

    paragraphs = re.split(r"\r?\n\s*\r?\n", text.strip())
    wrapped_paragraphs = [
        textwrap.fill(
            p.strip(),
            width=width,
            initial_indent=prefix,
            subsequent_indent=prefix,
            break_long_words=break_long_words,
        )
        for p in paragraphs
        if p.strip()
    ]
    output = "\n\n".join(wrapped_paragraphs)
    out_lines = output.splitlines()
    return {
        "output": output,
        "lines": len(out_lines),
        "max_line_length": max((len(line) for line in out_lines), default=0),
        "width": width,
    }

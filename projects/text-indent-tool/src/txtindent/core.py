"""Core logic for adjusting text indentation."""

from __future__ import annotations

import textwrap
from typing import Any

VALID_MODES = {"indent", "dedent", "tabs_to_spaces", "spaces_to_tabs"}


def adjust_indent(text: str, mode: str = "indent", size: int = 4) -> dict[str, Any]:
    """Adjust indentation of text using the requested mode and width."""
    if mode not in VALID_MODES:
        msg = f"Invalid mode '{mode}'. Choose from: {', '.join(sorted(VALID_MODES))}."
        raise ValueError(msg)
    if isinstance(size, bool) or not isinstance(size, int) or size < 1 or size > 16:
        msg = "size must be an integer between 1 and 16."
        raise ValueError(msg)

    lines = text.splitlines()
    if mode == "indent":
        prefix = " " * size
        out_lines = [f"{prefix}{line}" if line.strip() else line for line in lines]
        output = "\n".join(out_lines)
    elif mode == "dedent":
        output = textwrap.dedent(text)
    elif mode == "tabs_to_spaces":
        spaces = " " * size
        out_lines = []
        for line in lines:
            leading_len = len(line) - len(line.lstrip("\t"))
            out_lines.append((spaces * leading_len) + line[leading_len:])
        output = "\n".join(out_lines)
    else:
        spaces = " " * size
        out_lines = []
        for line in lines:
            leading_len = len(line) - len(line.lstrip(" "))
            tabs = leading_len // size
            rem = leading_len % size
            out_lines.append(("\t" * tabs) + (" " * rem) + line[leading_len:])
        output = "\n".join(out_lines)

    return {"output": output, "mode": mode, "line_count": len(output.splitlines())}

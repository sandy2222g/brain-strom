from __future__ import annotations

import textwrap


def wrap_lines(text: str, width: int = 72) -> dict[str, str | int]:
    """Wrap each non-blank line independently while keeping blank lines."""
    if width < 10 or width > 500:
        raise ValueError(f"Width must be between 10 and 500, got {width}.")

    if not text:
        return {"output": "", "width": width, "original_lines": 0, "output_lines": 0}

    input_lines = text.splitlines()
    out_lines: list[str] = []

    for line in input_lines:
        if not line.strip():
            out_lines.append("")
        else:
            out_lines.extend(textwrap.fill(line, width=width).splitlines())

    return {
        "output": "\n".join(out_lines),
        "width": width,
        "original_lines": len(input_lines),
        "output_lines": len(out_lines),
    }

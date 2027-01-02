"""Pure-stdlib HTTP header folder."""

from __future__ import annotations

import textwrap


def fold_header(name: str, value: str, width: int = 78) -> dict:
    """Wrap a long HTTP header value across lines with single-space continuation."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("name must not be empty")
    if width < 20:
        raise ValueError("width must be >= 20")

    full_line = f"{clean_name}: {value.strip()}"
    wrapped = textwrap.wrap(
        full_line,
        width=width,
        subsequent_indent=" ",
        break_long_words=False,
        break_on_hyphens=False,
    )
    if not wrapped:
        wrapped = [f"{clean_name}:"]

    return {"output": "\n".join(wrapped), "lines": len(wrapped)}

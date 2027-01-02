"""Pure stdlib text wrap-to-list utility."""

import textwrap


def wrap_to_list(text: str, width: int = 70) -> dict[str, list[str] | int]:
    """Wrap text into a list of lines using textwrap.wrap."""
    if width < 10 or width > 500:
        raise ValueError("width must be between 10 and 500")
    lines = textwrap.wrap(text, width=width)
    return {"lines": lines, "count": len(lines)}

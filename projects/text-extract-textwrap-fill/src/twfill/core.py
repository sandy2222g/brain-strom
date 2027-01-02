"""Pure stdlib text wrapper."""

import textwrap


def fill_text(text: str, width: int = 70) -> dict[str, str | int]:
    """Wrap text to the given width using textwrap.fill."""
    if width < 10 or width > 500:
        raise ValueError("width must be between 10 and 500")
    output = textwrap.fill(text, width=width)
    return {
        "output": output,
        "lines": len(output.splitlines()),
        "width": width,
    }

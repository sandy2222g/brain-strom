"""Pure stdlib text shortener."""

import textwrap


def shorten_text(
    text: str,
    width: int = 80,
    placeholder: str = "...",
) -> dict[str, str | bool | int]:
    """Shorten text to fit within width using textwrap.shorten."""
    if width < len(placeholder):
        raise ValueError("width must be >= len(placeholder)")
    collapsed = " ".join(text.split())
    output = textwrap.shorten(text, width=width, placeholder=placeholder)
    return {
        "output": output,
        "truncated": output != collapsed,
        "length": len(output),
    }

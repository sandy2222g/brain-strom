"""Pure stdlib text indenter."""

import textwrap


def indent_text(text: str, prefix: str = "    ") -> dict[str, str | int]:
    """Indent non-empty lines of text using textwrap.indent."""
    output = textwrap.indent(text, prefix)
    return {
        "output": output,
        "lines": len(output.splitlines()),
    }

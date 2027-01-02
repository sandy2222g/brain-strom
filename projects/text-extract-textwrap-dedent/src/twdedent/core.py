"""Pure stdlib text dedenter."""

import textwrap


def dedent_text(text: str) -> dict[str, str | int]:
    """Remove common leading whitespace using textwrap.dedent."""
    output = textwrap.dedent(text)
    return {
        "output": output,
        "removed_chars": len(text) - len(output),
    }

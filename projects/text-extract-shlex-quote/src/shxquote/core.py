"""Pure stdlib shell quoter."""

import shlex


def quote_shell(text: str) -> dict[str, str | bool]:
    """Return a shell-escaped version of text using shlex.quote."""
    quoted = shlex.quote(text)
    return {
        "quoted": quoted,
        "changed": quoted != text,
    }

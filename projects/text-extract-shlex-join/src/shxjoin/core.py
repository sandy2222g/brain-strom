"""Pure stdlib shell command joiner."""

import shlex


def join_shell(tokens: list[str]) -> dict[str, str | int]:
    """Join tokens into a safely quoted shell command string."""
    return {
        "command": shlex.join(tokens),
        "token_count": len(tokens),
    }

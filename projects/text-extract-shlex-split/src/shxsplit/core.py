"""Pure stdlib shell command splitter."""

import shlex


def split_shell(command: str) -> dict[str, list[str] | int]:
    """Split a shell command string into tokens using shlex.split."""
    tokens = shlex.split(command)
    return {"tokens": tokens, "count": len(tokens)}

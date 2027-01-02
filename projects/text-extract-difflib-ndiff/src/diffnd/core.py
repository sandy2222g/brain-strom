"""Pure stdlib ndiff generator."""

import difflib


def ndiff_text(left: str, right: str) -> dict[str, str | int]:
    """Generate an ndiff comparison and count added, removed, and unchanged lines."""
    lines = list(difflib.ndiff(left.splitlines(), right.splitlines()))
    added = sum(1 for line in lines if line.startswith("+ "))
    removed = sum(1 for line in lines if line.startswith("- "))
    unchanged = sum(1 for line in lines if line.startswith("  "))
    return {
        "diff": "\n".join(lines),
        "added": added,
        "removed": removed,
        "unchanged": unchanged,
    }

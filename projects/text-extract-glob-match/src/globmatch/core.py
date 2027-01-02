"""Pure stdlib glob line matcher."""

import fnmatch


def match_globs(lines: list[str], pattern: str) -> dict[str, list[str] | int]:
    """Filter lines that match the given glob pattern."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    matched = [line for line in lines if fnmatch.fnmatch(line, pattern)]
    return {"matched": matched, "count": len(matched)}

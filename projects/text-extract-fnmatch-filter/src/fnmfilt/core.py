"""Pure stdlib fnmatch line filter."""

import fnmatch


def filter_globs(
    lines: list[str],
    pattern: str,
    invert: bool = False,
) -> dict[str, list[str] | int]:
    """Filter lines matching (or not matching when invert=True) a glob pattern."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    items = [
        line
        for line in lines
        if fnmatch.fnmatch(line, pattern) != invert
    ]
    return {"items": items, "count": len(items)}

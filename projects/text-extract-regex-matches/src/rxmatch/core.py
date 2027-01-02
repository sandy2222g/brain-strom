"""Pure stdlib regex match extractor."""

import re


def extract_matches(
    text: str,
    pattern: str,
    ignore_case: bool = False,
) -> dict[str, list[str] | int]:
    """Extract all regex matches from text."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    flags = re.IGNORECASE if ignore_case else 0
    try:
        compiled = re.compile(pattern, flags)
    except re.error as exc:
        raise ValueError(f"invalid regex pattern: {exc}") from exc

    matches = [m.group(0) for m in compiled.finditer(text)]
    return {"matches": matches, "count": len(matches)}

"""Pure stdlib regex group extractor."""

import re
from typing import Any


def extract_groups(text: str, pattern: str) -> dict[str, Any]:
    """Extract regex matches along with positional and named capture groups."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    try:
        compiled = re.compile(pattern)
    except re.error as exc:
        raise ValueError(f"invalid regex pattern: {exc}") from exc

    matches = [
        {
            "full": m.group(0),
            "groups": list(m.groups()),
            "named": m.groupdict(),
        }
        for m in compiled.finditer(text)
    ]
    return {"matches": matches, "count": len(matches)}

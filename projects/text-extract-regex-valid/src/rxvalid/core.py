"""Pure stdlib regex validator."""

import re
from typing import Any


def validate_regex(pattern: str) -> dict[str, Any]:
    """Validate a regex pattern and report group metadata."""
    try:
        compiled = re.compile(pattern)
    except re.error as exc:
        return {
            "valid": False,
            "error": str(exc),
            "groups": 0,
            "groupindex": {},
        }
    return {
        "valid": True,
        "error": None,
        "groups": compiled.groups,
        "groupindex": dict(compiled.groupindex),
    }

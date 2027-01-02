"""Pure stdlib regex escaper."""

import re


def escape_regex(text: str) -> dict[str, str | int]:
    """Escape special regular expression characters in text."""
    escaped = re.escape(text)
    return {
        "escaped": escaped,
        "original_length": len(text),
        "escaped_length": len(escaped),
    }

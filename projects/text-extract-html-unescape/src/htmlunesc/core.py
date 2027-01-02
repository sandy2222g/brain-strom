"""Pure stdlib HTML unescaper."""

import html


def unescape_html(text: str) -> dict[str, str | bool]:
    """Unescape HTML entities using html.unescape."""
    unescaped = html.unescape(text)
    return {
        "unescaped": unescaped,
        "changed": unescaped != text,
    }

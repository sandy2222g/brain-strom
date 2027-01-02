"""Pure stdlib HTML escaper."""

import html


def escape_html(text: str, quote: bool = True) -> dict[str, str | bool]:
    """Escape HTML special characters using html.escape."""
    escaped = html.escape(text, quote=quote)
    return {
        "escaped": escaped,
        "changed": escaped != text,
    }

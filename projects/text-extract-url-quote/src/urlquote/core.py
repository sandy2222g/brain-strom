"""Pure stdlib URL component quoter."""

from urllib.parse import quote


def quote_url_part(text: str, safe: str = "") -> dict[str, str | bool]:
    """Percent-encode a URL component using urllib.parse.quote."""
    encoded = quote(text, safe=safe)
    return {
        "encoded": encoded,
        "changed": encoded != text,
    }

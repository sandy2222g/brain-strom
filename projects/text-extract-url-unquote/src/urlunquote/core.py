"""Pure stdlib URL component unquoter."""

from urllib.parse import unquote, unquote_plus


def unquote_url_part(text: str, plus: bool = False) -> dict[str, str | bool]:
    """Decode a percent-encoded URL component."""
    decoded = unquote_plus(text) if plus else unquote(text)
    return {
        "decoded": decoded,
        "changed": decoded != text,
    }

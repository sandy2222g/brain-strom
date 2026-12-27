"""Pure stdlib helpers for slug generation and UTM URL building."""

from __future__ import annotations

import re
import unicodedata
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def slugify(text: str, separator: str = "-", max_length: int | None = None) -> str:
    """Convert ``text`` into an ASCII lowercase URL slug."""
    if not separator:
        raise ValueError("separator must not be empty")
    if max_length is not None and (isinstance(max_length, bool) or max_length < 1):
        raise ValueError("max_length must be >= 1")

    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", separator, ascii_text).strip(separator)
    if max_length is not None and len(slug) > max_length:
        slug = slug[:max_length].rstrip(separator)
    return slug


def build_url(
    base_url: str,
    title: str,
    utm_source: str = "",
    utm_medium: str = "",
    utm_campaign: str = "",
    max_length: int | None = None,
) -> dict[str, str]:
    """Append a generated slug path and optional UTM params to ``base_url``."""
    parts = urlsplit(base_url.strip())
    if not parts.scheme or not parts.netloc:
        raise ValueError("base_url must include scheme and host (e.g. https://example.com)")

    slug = slugify(title, max_length=max_length)
    base_path = parts.path.rstrip("/")
    path = f"{base_path}/{slug}" if slug else (base_path or "/")

    params = dict(parse_qsl(parts.query, keep_blank_values=True))
    for key, value in (
        ("utm_source", utm_source.strip()),
        ("utm_medium", utm_medium.strip()),
        ("utm_campaign", utm_campaign.strip()),
    ):
        if value:
            params[key] = value

    url = urlunsplit((parts.scheme, parts.netloc, path, urlencode(params), parts.fragment))
    return {"slug": slug, "url": url}

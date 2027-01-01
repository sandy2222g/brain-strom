"""Core logic for resolving HTTP Content-Location headers."""

from __future__ import annotations

from typing import Any
from urllib.parse import urljoin, urlsplit


def resolve_content_location(request_url: str, content_location: str) -> dict[str, Any]:
    """Resolve an HTTP Content-Location header against a request URL."""
    base = request_url.strip()
    loc = content_location.strip()
    if not loc:
        msg = "content_location must be a non-empty string."
        raise ValueError(msg)

    base_parts = urlsplit(base)
    if not base_parts.scheme or not base_parts.netloc:
        msg = "request_url must include scheme and host."
        raise ValueError(msg)

    loc_parts = urlsplit(loc)
    is_relative = not (loc_parts.scheme and loc_parts.netloc)
    resolved = urljoin(base, loc)
    res_parts = urlsplit(resolved)
    same_origin = (
        res_parts.scheme.lower() == base_parts.scheme.lower()
        and res_parts.netloc.lower() == base_parts.netloc.lower()
    )
    return {
        "resolved_url": resolved,
        "same_origin": same_origin,
        "is_relative": is_relative,
    }

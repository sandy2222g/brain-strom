"""Core logic for resolving HTTP Location headers against a base URL."""

from __future__ import annotations

from typing import Any
from urllib.parse import urljoin, urlsplit


def resolve_location(base_url: str, location: str) -> dict[str, Any]:
    """Resolve an HTTP Location header against a base URL."""
    base = base_url.strip()
    loc = location.strip()
    if not loc:
        msg = "location must be a non-empty string."
        raise ValueError(msg)

    base_parts = urlsplit(base)
    if not base_parts.scheme or not base_parts.netloc:
        msg = "base_url must include scheme and host (e.g. https://example.com)."
        raise ValueError(msg)

    resolved = urljoin(base, loc)
    res_parts = urlsplit(resolved)
    same_origin = (
        res_parts.scheme.lower() == base_parts.scheme.lower()
        and res_parts.netloc.lower() == base_parts.netloc.lower()
    )
    return {
        "base_url": base,
        "location": loc,
        "resolved_url": resolved,
        "same_origin": same_origin,
    }

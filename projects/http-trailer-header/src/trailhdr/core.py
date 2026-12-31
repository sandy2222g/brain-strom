"""Core logic for validating HTTP Trailer header fields (RFC 9110)."""

from __future__ import annotations

from typing import Any

FORBIDDEN_TRAILERS = {
    "transfer-encoding",
    "content-length",
    "host",
    "cache-control",
    "expect",
    "max-forwards",
    "pragma",
    "range",
    "te",
}


def validate_trailer(headers: list[str]) -> dict[str, Any]:
    """Validate candidate HTTP Trailer field names."""
    if not isinstance(headers, list) or not headers:
        msg = "headers must be a non-empty list."
        raise ValueError(msg)

    allowed: list[str] = []
    forbidden: list[str] = []
    seen: set[str] = set()
    for raw in headers:
        name = raw.strip()
        if not name:
            continue
        key = name.lower()
        if key in seen:
            continue
        seen.add(key)
        if key in FORBIDDEN_TRAILERS:
            forbidden.append(name)
        else:
            allowed.append(name)

    if not allowed and not forbidden:
        msg = "headers must contain at least one field name."
        raise ValueError(msg)

    return {
        "valid": len(forbidden) == 0,
        "allowed": allowed,
        "forbidden": forbidden,
        "header": ", ".join(allowed),
    }

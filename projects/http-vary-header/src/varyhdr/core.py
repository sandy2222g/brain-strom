"""Core logic for normalizing and linting HTTP Vary headers."""

from __future__ import annotations

from typing import Any


def normalize_vary(header: str) -> dict[str, Any]:
    """Normalize an HTTP Vary header value and warn on wildcard '*'."""
    if not isinstance(header, str) or not header.strip():
        msg = "Vary header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("vary:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Vary header must contain at least one field name."
        raise ValueError(msg)

    seen: set[str] = set()
    fields: list[str] = []
    for part in raw.split(","):
        token = part.strip()
        if not token:
            continue
        key = token.lower()
        if key in seen:
            continue
        seen.add(key)
        fields.append("*" if token == "*" else token.title())

    if not fields:
        msg = "Vary header must contain at least one field name."
        raise ValueError(msg)

    has_wildcard = "*" in fields
    warnings: list[str] = []
    if has_wildcard:
        warnings.append("Vary: * prevents shared caches from reusing the response.")

    return {
        "header": ", ".join(fields),
        "fields": fields,
        "has_wildcard": has_wildcard,
        "warnings": warnings,
    }

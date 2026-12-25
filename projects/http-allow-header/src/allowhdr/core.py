"""Core logic for building HTTP Allow response headers."""

from __future__ import annotations

from typing import Any

CANONICAL_METHODS = [
    "GET",
    "HEAD",
    "POST",
    "PUT",
    "DELETE",
    "CONNECT",
    "OPTIONS",
    "TRACE",
    "PATCH",
]
_VALID_SET = set(CANONICAL_METHODS)


def build_allow_header(methods: list[str]) -> dict[str, Any]:
    """Validate, deduplicate, and canonically order HTTP methods for an Allow header."""
    if not isinstance(methods, list) or not methods:
        msg = "methods must be a non-empty list."
        raise ValueError(msg)

    selected: set[str] = set()
    for m in methods:
        name = m.strip().upper()
        if not name:
            continue
        if name not in _VALID_SET:
            msg = f"Unknown HTTP method: {m!r}"
            raise ValueError(msg)
        selected.add(name)

    if not selected:
        msg = "methods must contain at least one valid HTTP method."
        raise ValueError(msg)

    ordered = [m for m in CANONICAL_METHODS if m in selected]
    return {
        "header": ", ".join(ordered),
        "methods": ordered,
        "count": len(ordered),
    }

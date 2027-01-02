"""Pure-stdlib HTTP Access-Control-Allow-Methods builder."""

from __future__ import annotations

CANONICAL_METHODS = (
    "GET",
    "HEAD",
    "POST",
    "PUT",
    "DELETE",
    "CONNECT",
    "OPTIONS",
    "TRACE",
    "PATCH",
)
_ALLOWED = frozenset(CANONICAL_METHODS) | {"*"}


def build_allow_methods(methods: list[str]) -> dict:
    """Validate, uppercase, deduplicate in canonical order, and format header."""
    selected: set[str] = set()
    for raw in methods:
        token = raw.strip().upper()
        if not token:
            continue
        if token not in _ALLOWED:
            raise ValueError(f"unknown HTTP method: {token}")
        selected.add(token)

    if not selected:
        raise ValueError("methods must contain at least one HTTP method")

    ordered = ["*"] if "*" in selected else [m for m in CANONICAL_METHODS if m in selected]

    return {
        "header": f"Access-Control-Allow-Methods: {', '.join(ordered)}",
        "methods": ordered,
        "count": len(ordered),
    }

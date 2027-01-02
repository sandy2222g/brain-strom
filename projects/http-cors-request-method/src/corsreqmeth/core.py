"""Pure-stdlib HTTP Access-Control-Request-Method checker."""

from __future__ import annotations

SIMPLE_METHODS = frozenset({"GET", "HEAD", "POST"})


def check_request_method(method: str, allowed: list[str]) -> dict:
    """Check whether a CORS request method is allowed and whether it is simple."""
    clean_method = method.strip().upper()
    if not clean_method:
        raise ValueError("method must not be empty")

    norm_allowed = {m.strip().upper() for m in allowed if m.strip()}
    is_allowed = "*" in norm_allowed or clean_method in norm_allowed

    return {
        "allowed": is_allowed,
        "method": clean_method,
        "is_simple": clean_method in SIMPLE_METHODS,
    }

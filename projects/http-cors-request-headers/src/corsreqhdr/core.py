"""Pure-stdlib HTTP Access-Control-Request-Headers checker."""

from __future__ import annotations


def check_request_headers(requested: list[str], allowed: list[str]) -> dict:
    """Compare requested CORS headers against an allowlist case-insensitively."""
    norm_allowed = {h.strip().lower() for h in allowed if h.strip()}
    wildcard = "*" in norm_allowed

    permitted: list[str] = []
    denied: list[str] = []
    for raw in requested:
        item = raw.strip()
        if not item:
            continue
        if wildcard or item.lower() in norm_allowed:
            permitted.append(item)
        else:
            denied.append(item)

    return {
        "allowed": not denied,
        "permitted": permitted,
        "denied": denied,
    }

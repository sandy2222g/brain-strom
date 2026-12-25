"""Reference table and lookup helpers for HTTP Referrer-Policy values."""

from __future__ import annotations

from typing import Any

_POLICIES: dict[str, dict[str, Any]] = {
    "no-referrer": {
        "policy": "no-referrer",
        "privacy_level": "strict",
        "sends_on_downgrade": False,
        "cross_origin": "none",
        "description": "Omits the Referer header entirely on all requests.",
    },
    "no-referrer-when-downgrade": {
        "policy": "no-referrer-when-downgrade",
        "privacy_level": "moderate",
        "sends_on_downgrade": False,
        "cross_origin": "full URL (same security level)",
        "description": "Sends full URL when protocol security stays the same; omits on HTTPS to HTTP.",
    },
    "origin": {
        "policy": "origin",
        "privacy_level": "strict",
        "sends_on_downgrade": True,
        "cross_origin": "origin only",
        "description": "Only sends the origin (scheme, host, port) for all requests.",
    },
    "origin-when-cross-origin": {
        "policy": "origin-when-cross-origin",
        "privacy_level": "moderate",
        "sends_on_downgrade": True,
        "cross_origin": "origin only",
        "description": "Sends full URL for same-origin requests and only the origin cross-origin.",
    },
    "same-origin": {
        "policy": "same-origin",
        "privacy_level": "strict",
        "sends_on_downgrade": False,
        "cross_origin": "none",
        "description": "Sends the Referer header for same-origin requests only.",
    },
    "strict-origin": {
        "policy": "strict-origin",
        "privacy_level": "strict",
        "sends_on_downgrade": False,
        "cross_origin": "origin only (same security level)",
        "description": "Sends only the origin when security stays the same; omits on downgrade.",
    },
    "strict-origin-when-cross-origin": {
        "policy": "strict-origin-when-cross-origin",
        "privacy_level": "high",
        "sends_on_downgrade": False,
        "cross_origin": "origin only (same security level)",
        "description": "Default in modern browsers: full URL same-origin, origin cross-origin, none on downgrade.",
    },
    "unsafe-url": {
        "policy": "unsafe-url",
        "privacy_level": "low",
        "sends_on_downgrade": True,
        "cross_origin": "full URL",
        "description": "Always sends the full URL, including path and query, even on HTTPS to HTTP.",
    },
}


def lookup_policy(policy: str) -> dict[str, Any]:
    """Case-insensitive lookup for a standard Referrer-Policy value."""
    key = policy.strip().lower()
    if key not in _POLICIES:
        msg = f"Unknown Referrer-Policy: {policy!r}"
        raise ValueError(msg)
    return dict(_POLICIES[key])


def list_policies() -> list[dict[str, Any]]:
    """Return all standard Referrer-Policy values sorted alphabetically."""
    return [dict(_POLICIES[k]) for k in sorted(_POLICIES)]

"""Core logic for inspecting HTTP redirect status codes."""

from __future__ import annotations

from typing import Any

REDIRECTS: dict[int, dict[str, Any]] = {
    301: {
        "status": 301,
        "permanent": True,
        "preserves_method": False,
        "cacheable": True,
        "description": "Moved Permanently — clients may change POST to GET.",
    },
    302: {
        "status": 302,
        "permanent": False,
        "preserves_method": False,
        "cacheable": False,
        "description": "Found — temporary redirect; clients may change POST to GET.",
    },
    303: {
        "status": 303,
        "permanent": False,
        "preserves_method": False,
        "cacheable": False,
        "description": "See Other — redirect target must be requested with GET.",
    },
    307: {
        "status": 307,
        "permanent": False,
        "preserves_method": True,
        "cacheable": False,
        "description": "Temporary Redirect — method and body must not change.",
    },
    308: {
        "status": 308,
        "permanent": True,
        "preserves_method": True,
        "cacheable": True,
        "description": "Permanent Redirect — method and body must not change.",
    },
}


def check_redirect(status: int) -> dict[str, Any]:
    """Return semantics for a standard HTTP redirect status code."""
    if isinstance(status, bool) or not isinstance(status, int):
        msg = "status must be an integer."
        raise TypeError(msg)
    if status not in REDIRECTS:
        msg = f"Unsupported redirect status: {status}. Choose from: {sorted(REDIRECTS)}."
        raise ValueError(msg)
    return dict(REDIRECTS[status])

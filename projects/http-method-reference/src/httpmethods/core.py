"""Reference table and lookup helpers for standard HTTP methods."""

from __future__ import annotations

from typing import Any

_METHODS: dict[str, dict[str, Any]] = {
    "CONNECT": {
        "method": "CONNECT",
        "safe": False,
        "idempotent": False,
        "cacheable": False,
        "request_body": False,
        "description": "Establishes a tunnel to the server identified by the target resource.",
    },
    "DELETE": {
        "method": "DELETE",
        "safe": False,
        "idempotent": True,
        "cacheable": False,
        "request_body": False,
        "description": "Removes the specified resource.",
    },
    "GET": {
        "method": "GET",
        "safe": True,
        "idempotent": True,
        "cacheable": True,
        "request_body": False,
        "description": "Requests a representation of the specified resource.",
    },
    "HEAD": {
        "method": "HEAD",
        "safe": True,
        "idempotent": True,
        "cacheable": True,
        "request_body": False,
        "description": "Requests the headers that a GET request would return, without a body.",
    },
    "OPTIONS": {
        "method": "OPTIONS",
        "safe": True,
        "idempotent": True,
        "cacheable": False,
        "request_body": False,
        "description": "Describes the communication options for the target resource.",
    },
    "PATCH": {
        "method": "PATCH",
        "safe": False,
        "idempotent": False,
        "cacheable": False,
        "request_body": True,
        "description": "Applies partial modifications to a resource.",
    },
    "POST": {
        "method": "POST",
        "safe": False,
        "idempotent": False,
        "cacheable": True,
        "request_body": True,
        "description": "Submits an entity to the specified resource, often causing state changes.",
    },
    "PUT": {
        "method": "PUT",
        "safe": False,
        "idempotent": True,
        "cacheable": False,
        "request_body": True,
        "description": "Replaces all current representations of the target resource with the payload.",
    },
    "TRACE": {
        "method": "TRACE",
        "safe": True,
        "idempotent": True,
        "cacheable": False,
        "request_body": False,
        "description": "Performs a message loop-back test along the path to the target resource.",
    },
}


def lookup_method(method: str) -> dict[str, Any]:
    """Case-insensitive lookup for a standard HTTP method."""
    key = method.strip().upper()
    if key not in _METHODS:
        msg = f"Unknown HTTP method: {method!r}"
        raise ValueError(msg)
    return dict(_METHODS[key])


def list_methods() -> list[dict[str, Any]]:
    """Return all standard HTTP methods sorted alphabetically."""
    return [dict(_METHODS[k]) for k in sorted(_METHODS)]

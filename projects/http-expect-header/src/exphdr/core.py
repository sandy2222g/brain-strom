"""Core logic for inspecting HTTP Expect request headers."""

from __future__ import annotations

from typing import Any


def check_expect(header: str) -> dict[str, Any]:
    """Inspect an HTTP Expect header value."""
    if not isinstance(header, str) or not header.strip():
        msg = "Expect header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("expect:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Expect header must contain a directive."
        raise ValueError(msg)

    directive = raw.lower()
    if directive == "100-continue":
        return {
            "directive": directive,
            "is_continue": True,
            "status_on_fail": 417,
            "explanation": "Client requests a 100 Continue interim response before sending the body.",
        }

    return {
        "directive": directive,
        "is_continue": False,
        "status_on_fail": 417,
        "explanation": f"Unrecognized Expect directive {directive!r}; server should reply 417 Expectation Failed.",
    }

"""Pure-stdlib HTTP Access-Control-Allow-Credentials validator."""

from __future__ import annotations


def check_cors_credentials(allow_origin: str, allow_credentials: bool = True) -> dict:
    """Validate Access-Control-Allow-Origin + Access-Control-Allow-Credentials."""
    origin = allow_origin.strip()
    if not origin:
        raise ValueError("allow_origin must not be empty")

    if allow_credentials and origin == "*":
        return {
            "valid": False,
            "header": None,
            "reason": "Access-Control-Allow-Credentials cannot be true when origin is '*'",
        }

    header = "Access-Control-Allow-Credentials: true" if allow_credentials else None
    return {
        "valid": True,
        "header": header,
        "reason": "ok",
    }

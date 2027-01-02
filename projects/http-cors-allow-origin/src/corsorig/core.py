"""Pure-stdlib HTTP Access-Control-Allow-Origin matcher."""

from __future__ import annotations


def match_origin(request_origin: str, allowed_origins: list[str]) -> dict:
    """Match a request Origin against an allowlist supporting exact match or '*'."""
    origin = request_origin.strip()
    if not origin:
        raise ValueError("request_origin must not be empty")

    cleaned = {o.strip() for o in allowed_origins if o.strip()}
    if origin in cleaned:
        return {
            "allowed": True,
            "header": f"Access-Control-Allow-Origin: {origin}",
            "vary_origin": True,
        }
    if "*" in cleaned:
        return {
            "allowed": True,
            "header": "Access-Control-Allow-Origin: *",
            "vary_origin": False,
        }
    return {"allowed": False, "header": None, "vary_origin": True}

"""Pure-stdlib HTTP CORS preflight checker."""

from __future__ import annotations


def check_preflight(
    method: str,
    origin: str,
    allowed_origins: list[str],
    allowed_methods: list[str],
) -> dict:
    """Evaluate a CORS preflight request against allowed origins and methods."""
    clean_method = method.strip().upper()
    clean_origin = origin.strip()
    if not clean_method:
        raise ValueError("method must not be empty")
    if not clean_origin:
        raise ValueError("origin must not be empty")

    norm_origins = {o.strip() for o in allowed_origins if o.strip()}
    norm_methods = {m.strip().upper() for m in allowed_methods if m.strip()}

    wildcard_origin = "*" in norm_origins
    origin_ok = wildcard_origin or clean_origin in norm_origins
    method_ok = "*" in norm_methods or clean_method in norm_methods
    allowed = origin_ok and method_ok

    headers: dict[str, str] = {}
    if origin_ok:
        headers["Access-Control-Allow-Origin"] = "*" if wildcard_origin else clean_origin
    if allowed:
        headers["Access-Control-Allow-Methods"] = ", ".join(sorted(norm_methods))

    return {
        "allowed": allowed,
        "origin_ok": origin_ok,
        "method_ok": method_ok,
        "headers": headers,
    }

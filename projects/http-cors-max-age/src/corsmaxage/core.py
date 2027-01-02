"""Pure-stdlib HTTP Access-Control-Max-Age header builder."""

from __future__ import annotations


def build_max_age(seconds: int, browser_cap: int = 86400) -> dict:
    """Build an Access-Control-Max-Age header value with optional browser cap."""
    if seconds < 0:
        raise ValueError("seconds must be >= 0")
    if browser_cap < 0:
        raise ValueError("browser_cap must be >= 0")

    capped = seconds > browser_cap
    effective = browser_cap if capped else seconds
    return {
        "header": f"Access-Control-Max-Age: {effective}",
        "requested": seconds,
        "effective": effective,
        "capped": capped,
    }

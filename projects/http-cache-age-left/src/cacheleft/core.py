"""Pure-stdlib HTTP cache freshness calculator."""

from __future__ import annotations


def compute_freshness(
    max_age: int,
    age: int = 0,
    s_maxage: int | None = None,
    shared_cache: bool = False,
) -> dict:
    """Compute effective TTL and remaining freshness seconds."""
    if max_age < 0:
        raise ValueError("max_age must be >= 0")
    if age < 0:
        raise ValueError("age must be >= 0")
    if s_maxage is not None and s_maxage < 0:
        raise ValueError("s_maxage must be >= 0")

    effective_ttl = s_maxage if (shared_cache and s_maxage is not None) else max_age
    remaining_seconds = max(0, effective_ttl - age)
    return {
        "effective_ttl": effective_ttl,
        "remaining_seconds": remaining_seconds,
        "fresh": remaining_seconds > 0,
    }

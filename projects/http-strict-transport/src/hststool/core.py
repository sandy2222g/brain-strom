"""Core logic for building HTTP Strict-Transport-Security (HSTS) headers."""

from __future__ import annotations

from typing import Any

PRELOAD_MIN_MAX_AGE = 31536000


def build_hsts(
    max_age: int = PRELOAD_MIN_MAX_AGE,
    include_subdomains: bool = True,
    preload: bool = False,
) -> dict[str, Any]:
    """Build an HSTS header value and evaluate preload eligibility."""
    if isinstance(max_age, bool) or not isinstance(max_age, int):
        msg = "max_age must be an integer."
        raise TypeError(msg)
    if max_age < 0:
        msg = "max_age must be non-negative."
        raise ValueError(msg)

    parts = [f"max-age={max_age}"]
    if include_subdomains:
        parts.append("includeSubDomains")
    if preload:
        parts.append("preload")

    warnings: list[str] = []
    if max_age == 0:
        warnings.append("max-age=0 disables HSTS in browsers.")
    elif max_age < PRELOAD_MIN_MAX_AGE:
        warnings.append("max-age is below 1 year (31536000s), which is required for preload.")
    if not include_subdomains:
        warnings.append("includeSubDomains is required for HSTS preload.")
    if preload and (max_age < PRELOAD_MIN_MAX_AGE or not include_subdomains):
        warnings.append("preload directive is set, but header does not meet preload requirements.")

    preload_ready = max_age >= PRELOAD_MIN_MAX_AGE and include_subdomains
    return {
        "header": "; ".join(parts),
        "preload_ready": preload_ready,
        "warnings": warnings,
    }

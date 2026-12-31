"""Core logic for building HTTP Reporting-Endpoints headers."""

from __future__ import annotations

from typing import Any


def build_reporting_endpoints(endpoints: dict[str, str]) -> dict[str, Any]:
    """Build a Reporting-Endpoints header value from name -> URL mappings."""
    if not isinstance(endpoints, dict) or not endpoints:
        msg = "endpoints must be a non-empty dict."
        raise ValueError(msg)

    parts: list[str] = []
    for name, url in endpoints.items():
        clean_name = name.strip()
        clean_url = url.strip()
        if not clean_name:
            msg = "Endpoint name must not be empty."
            raise ValueError(msg)
        if not clean_url.startswith(("http://", "https://")):
            msg = f"Invalid endpoint URL for {clean_name!r}: {clean_url!r}."
            raise ValueError(msg)
        parts.append(f'{clean_name}="{clean_url}"')

    return {
        "header": ", ".join(parts),
        "count": len(parts),
    }

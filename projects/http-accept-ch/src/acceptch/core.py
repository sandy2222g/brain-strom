"""Core logic for building HTTP Accept-CH Client Hints headers."""

from __future__ import annotations

from typing import Any

KNOWN_HINTS = {
    "sec-ch-ua": "Sec-CH-UA",
    "sec-ch-ua-mobile": "Sec-CH-UA-Mobile",
    "sec-ch-ua-platform": "Sec-CH-UA-Platform",
    "sec-ch-ua-arch": "Sec-CH-UA-Arch",
    "sec-ch-ua-model": "Sec-CH-UA-Model",
    "viewport-width": "Viewport-Width",
    "dpr": "DPR",
    "device-memory": "Device-Memory",
    "save-data": "Save-Data",
}


def build_accept_ch(hints: list[str]) -> dict[str, Any]:
    """Validate, deduplicate, and format HTTP Accept-CH hints."""
    if not isinstance(hints, list) or not hints:
        msg = "hints must be a non-empty list."
        raise ValueError(msg)

    seen: set[str] = set()
    canonical: list[str] = []
    for raw in hints:
        key = raw.strip().lower()
        if not key:
            continue
        if key not in KNOWN_HINTS:
            msg = f"Unknown Client Hint: {raw!r}."
            raise ValueError(msg)
        if key in seen:
            continue
        seen.add(key)
        canonical.append(KNOWN_HINTS[key])

    if not canonical:
        msg = "hints must contain at least one valid Client Hint."
        raise ValueError(msg)

    return {
        "header": ", ".join(canonical),
        "hints": canonical,
        "count": len(canonical),
    }

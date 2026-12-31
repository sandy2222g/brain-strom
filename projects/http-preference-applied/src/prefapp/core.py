"""Core logic for diffing HTTP Prefer vs Preference-Applied headers."""

from __future__ import annotations

from typing import Any


def _parse_prefs(header: str, prefix: str) -> dict[str, str | bool]:
    raw = header.strip()
    if raw.lower().startswith(prefix):
        raw = raw.split(":", 1)[1].strip()
    prefs: dict[str, str | bool] = {}
    if not raw:
        return prefs
    for part in raw.split(","):
        segment = part.split(";", 1)[0].strip()
        if not segment:
            continue
        if "=" in segment:
            k, v = segment.split("=", 1)
            ck = k.strip().lower()
            if ck:
                prefs[ck] = v.strip().strip('"')
        else:
            prefs[segment.lower()] = True
    return prefs


def diff_preferences(requested: str, applied: str) -> dict[str, Any]:
    """Compare requested Prefer header with applied Preference-Applied header."""
    if not isinstance(requested, str) or not requested.strip():
        msg = "requested Prefer header must be a non-empty string."
        raise ValueError(msg)

    req_map = _parse_prefs(requested, "prefer:")
    if not req_map:
        msg = "requested Prefer header must contain at least one preference."
        raise ValueError(msg)

    app_map = _parse_prefs(applied, "preference-applied:") if isinstance(applied, str) else {}
    honored: list[str] = []
    ignored: list[str] = []
    for key, val in req_map.items():
        if key in app_map and app_map[key] == val:
            honored.append(key)
        else:
            ignored.append(key)

    return {
        "requested": req_map,
        "applied": app_map,
        "honored": honored,
        "ignored": ignored,
    }

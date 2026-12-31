"""Core logic for building HTTP Critical-CH headers."""

from __future__ import annotations

from typing import Any


def build_critical_ch(
    hints: list[str],
    accept_ch: list[str] | None = None,
) -> dict[str, Any]:
    """Build a Critical-CH header and check consistency with Accept-CH."""
    if not isinstance(hints, list) or not hints:
        msg = "hints must be a non-empty list."
        raise ValueError(msg)

    seen: set[str] = set()
    clean_hints: list[str] = []
    for raw in hints:
        h = raw.strip()
        if not h:
            continue
        key = h.lower()
        if key in seen:
            continue
        seen.add(key)
        clean_hints.append(h)

    if not clean_hints:
        msg = "hints must contain at least one hint name."
        raise ValueError(msg)

    warnings: list[str] = []
    if accept_ch is not None:
        accepted = {h.strip().lower() for h in accept_ch if h.strip()}
        for h in clean_hints:
            if h.lower() not in accepted:
                warnings.append(f"Critical hint {h!r} is missing from Accept-CH.")

    return {
        "header": ", ".join(clean_hints),
        "hints": clean_hints,
        "warnings": warnings,
    }

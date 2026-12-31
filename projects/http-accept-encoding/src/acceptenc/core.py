"""Core logic for HTTP Accept-Encoding negotiation."""

from __future__ import annotations

from typing import Any


def _parse_header(header: str) -> list[dict[str, Any]]:
    raw = header.strip()
    if raw.lower().startswith("accept-encoding:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        return []

    parsed: list[dict[str, Any]] = []
    for part in raw.split(","):
        segment = part.strip()
        if not segment:
            continue
        pieces = [p.strip() for p in segment.split(";")]
        encoding = pieces[0].lower()
        q = 1.0
        for param in pieces[1:]:
            if param.lower().startswith("q="):
                q_str = param[2:].strip()
                try:
                    q = float(q_str)
                except ValueError as exc:
                    msg = f"Invalid quality value: {q_str!r}"
                    raise ValueError(msg) from exc
                if q < 0.0 or q > 1.0:
                    msg = f"Quality value must be between 0 and 1, got {q}"
                    raise ValueError(msg)
        parsed.append({"encoding": encoding, "q": q})

    parsed.sort(key=lambda item: item["q"], reverse=True)
    return parsed


def negotiate_encoding(header: str, available: list[str]) -> dict[str, Any]:
    """Negotiate the best matching encoding from available options."""
    clean_available = [enc.strip() for enc in available if enc.strip()]
    if not clean_available:
        msg = "available must contain at least one encoding."
        raise ValueError(msg)

    parsed = _parse_header(header)
    lower_map = {enc.lower(): enc for enc in clean_available}
    excluded = {item["encoding"] for item in parsed if item["q"] == 0.0}

    selected: str | None = None
    for entry in parsed:
        if entry["q"] == 0.0:
            continue
        enc = entry["encoding"]
        if enc == "*":
            for candidate in clean_available:
                if candidate.lower() not in excluded:
                    selected = candidate
                    break
            if selected is not None:
                break
        elif enc in lower_map:
            selected = lower_map[enc]
            break

    return {
        "selected": selected,
        "parsed": parsed,
        "available": clean_available,
    }

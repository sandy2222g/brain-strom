"""Core logic for HTTP Accept-Language parsing and negotiation."""

from __future__ import annotations

from typing import Any


def _parse_header(header: str) -> list[dict[str, Any]]:
    raw = header.strip()
    if raw.lower().startswith("accept-language:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        return []

    parsed: list[dict[str, Any]] = []
    for part in raw.split(","):
        segment = part.strip()
        if not segment:
            continue
        pieces = [p.strip() for p in segment.split(";")]
        tag = pieces[0].lower()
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
        parsed.append({"tag": tag, "q": q})

    parsed.sort(key=lambda item: item["q"], reverse=True)
    return parsed


def negotiate_language(header: str, available: list[str]) -> dict[str, Any]:
    """Negotiate the best matching language tag from available options."""
    clean_available = [lang.strip() for lang in available if lang.strip()]
    if not clean_available:
        msg = "available must contain at least one language tag."
        raise ValueError(msg)

    parsed = _parse_header(header)
    lower_map = {lang.lower(): lang for lang in clean_available}
    prefix_map: dict[str, str] = {}
    for lang in clean_available:
        primary = lang.lower().split("-", 1)[0]
        prefix_map.setdefault(primary, lang)

    selected: str | None = None
    for entry in parsed:
        if entry["q"] == 0.0:
            continue
        tag = entry["tag"]
        if tag == "*":
            selected = clean_available[0]
            break
        if tag in lower_map:
            selected = lower_map[tag]
            break
        primary = tag.split("-", 1)[0]
        if primary in prefix_map:
            selected = prefix_map[primary]
            break

    return {
        "selected": selected,
        "parsed": parsed,
        "available": clean_available,
    }

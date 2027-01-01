"""Core logic for HTTP Want-Digest negotiation."""

from __future__ import annotations

from typing import Any


def _parse_header(header: str) -> list[dict[str, Any]]:
    raw = header.strip()
    if raw.lower().startswith("want-digest:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        return []

    parsed: list[dict[str, Any]] = []
    for part in raw.split(","):
        segment = part.strip()
        if not segment:
            continue
        pieces = [p.strip() for p in segment.split(";")]
        algo = pieces[0].lower()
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
        parsed.append({"algorithm": algo, "q": q})

    parsed.sort(key=lambda item: item["q"], reverse=True)
    return parsed


def negotiate_digest(header: str, supported: list[str]) -> dict[str, Any]:
    """Negotiate the best matching digest algorithm from supported options."""
    clean_supported = [s.strip() for s in supported if s.strip()]
    if not clean_supported:
        msg = "supported must contain at least one algorithm."
        raise ValueError(msg)

    parsed = _parse_header(header)
    lower_map = {s.lower(): s for s in clean_supported}

    selected: str | None = None
    for entry in parsed:
        if entry["q"] == 0.0:
            continue
        if entry["algorithm"] in lower_map:
            selected = lower_map[entry["algorithm"]]
            break

    return {"selected": selected, "parsed": parsed}

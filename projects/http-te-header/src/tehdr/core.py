"""Core logic for parsing HTTP TE request headers."""

from __future__ import annotations

from typing import Any


def parse_te(header: str) -> dict[str, Any]:
    """Parse an HTTP TE header into weighted transfer-codings."""
    if not isinstance(header, str) or not header.strip():
        msg = "TE header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("te:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "TE header must contain at least one directive."
        raise ValueError(msg)

    items: list[dict[str, Any]] = []
    for part in raw.split(","):
        segment = part.strip()
        if not segment:
            continue
        pieces = [p.strip() for p in segment.split(";")]
        name = pieces[0].lower()
        if not name:
            continue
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
        items.append({"name": name, "q": q})

    if not items:
        msg = "TE header must contain at least one directive."
        raise ValueError(msg)

    items.sort(key=lambda item: item["q"], reverse=True)
    trailers = any(item["name"] == "trailers" and item["q"] > 0 for item in items)
    encodings = [item["name"] for item in items if item["name"] != "trailers" and item["q"] > 0]
    return {
        "items": items,
        "trailers": trailers,
        "encodings": encodings,
    }

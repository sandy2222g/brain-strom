"""Core logic for parsing HTTP Content-Type headers."""

from __future__ import annotations

from typing import Any


def parse_content_type(header: str) -> dict[str, Any]:
    """Parse an HTTP Content-Type header into media type and parameters."""
    if not isinstance(header, str) or not header.strip():
        msg = "Content-Type header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("content-type:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Content-Type header must contain a media type."
        raise ValueError(msg)

    segments = [s.strip() for s in raw.split(";")]
    media_type = segments[0].lower()
    if "/" not in media_type:
        msg = f"Invalid media type: {segments[0]!r}."
        raise ValueError(msg)

    main_type, subtype = media_type.split("/", 1)
    if not main_type or not subtype:
        msg = f"Invalid media type: {segments[0]!r}."
        raise ValueError(msg)

    params: dict[str, str] = {}
    for seg in segments[1:]:
        if "=" not in seg:
            continue
        k, v = seg.split("=", 1)
        clean_k = k.strip().lower()
        clean_v = v.strip().strip('"')
        if clean_k:
            params[clean_k] = clean_v

    return {
        "media_type": media_type,
        "type": main_type,
        "subtype": subtype,
        "charset": params.get("charset"),
        "params": params,
    }

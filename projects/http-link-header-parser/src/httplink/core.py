"""Core logic for parsing HTTP Link headers (RFC 8288)."""

from __future__ import annotations

import re
from typing import Any

_ENTRY_RE = re.compile(r"^\s*<([^>]+)>\s*(?:;\s*(.*))?$")
_PARAM_RE = re.compile(r'([A-Za-z0-9!#$&+\-.^_`|~*]+)\s*=\s*(?:"([^"]*)"|([^;\s]*))')


def parse_link_header(header: str) -> dict[str, Any]:
    """Parse an HTTP Link header string into structured link objects."""
    if not isinstance(header, str) or not header.strip():
        msg = "Link header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("link:"):
        raw = raw[5:].strip()
    if not raw:
        msg = "Link header must contain at least one link entry."
        raise ValueError(msg)

    links: list[dict[str, Any]] = []
    by_rel: dict[str, str] = {}

    for part in raw.split(","):
        segment = part.strip()
        if not segment:
            continue
        match = _ENTRY_RE.match(segment)
        if not match:
            msg = f"Invalid Link header entry: {segment!r}"
            raise ValueError(msg)
        url = match.group(1).strip()
        params_raw = match.group(2) or ""
        params: dict[str, str] = {}
        for pmatch in _PARAM_RE.finditer(params_raw):
            key = pmatch.group(1).lower()
            val = pmatch.group(2) if pmatch.group(2) is not None else pmatch.group(3)
            params[key] = val
        rel = params.get("rel", "")
        if rel:
            for rel_token in rel.split():
                by_rel[rel_token] = url
        links.append({"url": url, "rel": rel, "params": params})

    if not links:
        msg = "Link header must contain at least one link entry."
        raise ValueError(msg)

    return {"count": len(links), "links": links, "by_rel": by_rel}

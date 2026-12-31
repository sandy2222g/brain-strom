"""Core logic for parsing HTTP Connection headers."""

from __future__ import annotations

from typing import Any


def parse_connection(header: str) -> dict[str, Any]:
    """Parse an HTTP Connection header into normalized tokens and flags."""
    if not isinstance(header, str) or not header.strip():
        msg = "Connection header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("connection:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Connection header must contain at least one token."
        raise ValueError(msg)

    seen: set[str] = set()
    tokens: list[str] = []
    for part in raw.split(","):
        tok = part.strip().lower()
        if not tok or tok in seen:
            continue
        seen.add(tok)
        tokens.append(tok)

    if not tokens:
        msg = "Connection header must contain at least one token."
        raise ValueError(msg)

    return {
        "tokens": tokens,
        "keep_alive": "keep-alive" in seen,
        "close": "close" in seen,
        "upgrade": "upgrade" in seen,
    }

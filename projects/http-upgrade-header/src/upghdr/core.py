"""Core logic for parsing HTTP Upgrade headers."""

from __future__ import annotations

from typing import Any


def parse_upgrade(header: str) -> dict[str, Any]:
    """Parse an HTTP Upgrade header into protocol name/version entries."""
    if not isinstance(header, str) or not header.strip():
        msg = "Upgrade header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("upgrade:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Upgrade header must contain at least one protocol."
        raise ValueError(msg)

    protocols: list[dict[str, str | None]] = []
    names_lower: set[str] = set()
    for part in raw.split(","):
        entry = part.strip()
        if not entry:
            continue
        if "/" in entry:
            name, version = entry.split("/", 1)
            name = name.strip()
            version = version.strip() or None
        else:
            name = entry
            version = None
        if not name:
            continue
        names_lower.add(name.lower())
        protocols.append({"name": name, "version": version})

    if not protocols:
        msg = "Upgrade header must contain at least one protocol."
        raise ValueError(msg)

    return {
        "protocols": protocols,
        "websocket": "websocket" in names_lower,
        "h2c": "h2c" in names_lower,
    }

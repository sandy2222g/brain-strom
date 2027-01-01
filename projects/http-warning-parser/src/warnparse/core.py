"""Core logic for parsing HTTP Warning headers."""

from __future__ import annotations

import re
from typing import Any

_WARN_RE = re.compile(r'^(\d{3})\s+(\S+)\s+"([^"]*)"(?:\s+"([^"]*)")?$')


def parse_warning(header: str) -> dict[str, Any]:
    """Parse an HTTP Warning header into code, agent, text, and optional date."""
    if not isinstance(header, str) or not header.strip():
        msg = "Warning header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("warning:"):
        raw = raw.split(":", 1)[1].strip()
    match = _WARN_RE.match(raw)
    if not match:
        msg = f"Invalid Warning header format: {raw!r}."
        raise ValueError(msg)

    return {
        "code": int(match.group(1)),
        "agent": match.group(2),
        "text": match.group(3),
        "date": match.group(4),
    }

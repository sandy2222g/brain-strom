"""Core logic for validating HTTP From request headers."""

from __future__ import annotations

import re
from typing import Any

_EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+\-]+@([A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)+)$")


def validate_from_header(header: str) -> dict[str, Any]:
    """Validate an HTTP From header containing an email address."""
    if not isinstance(header, str) or not header.strip():
        msg = "From header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("from:"):
        raw = raw.split(":", 1)[1].strip()
    match = _EMAIL_RE.match(raw)
    if not match:
        msg = f"Invalid email address in From header: {raw!r}."
        raise ValueError(msg)

    return {
        "header": f"From: {raw}",
        "email": raw,
        "domain": match.group(1).lower(),
    }

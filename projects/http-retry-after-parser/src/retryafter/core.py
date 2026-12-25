"""Core logic for parsing HTTP Retry-After headers."""

from __future__ import annotations

from datetime import UTC
from email.utils import parsedate_to_datetime
from typing import Any


def parse_retry_after(header: str) -> dict[str, Any]:
    """Parse an HTTP Retry-After header (delay-seconds or HTTP-date)."""
    if not isinstance(header, str) or not header.strip():
        msg = "Retry-After header must be a non-empty string."
        raise ValueError(msg)

    raw = header.strip()
    if raw.lower().startswith("retry-after:"):
        raw = raw.split(":", 1)[1].strip()
    if not raw:
        msg = "Retry-After header must contain a value."
        raise ValueError(msg)

    if raw.lstrip("+-").isdigit():
        seconds = int(raw)
        if seconds < 0:
            msg = "Retry-After delay-seconds must be non-negative."
            raise ValueError(msg)
        return {
            "kind": "seconds",
            "delay_seconds": seconds,
            "iso_utc": None,
            "raw": raw,
        }

    try:
        dt = parsedate_to_datetime(raw)
    except (TypeError, ValueError) as exc:
        msg = f"Invalid Retry-After header value: {raw!r}"
        raise ValueError(msg) from exc

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    else:
        dt = dt.astimezone(UTC)

    return {
        "kind": "http_date",
        "delay_seconds": None,
        "iso_utc": dt.isoformat().replace("+00:00", "Z"),
        "raw": raw,
    }

"""Core logic for generating HTTP Date/Expires/Cache-Control headers."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from email.utils import format_datetime
from typing import Any


def build_date_headers(
    now_iso: str | None = None,
    max_age_seconds: int = 3600,
) -> dict[str, Any]:
    """Build RFC 7231 Date, Expires, Last-Modified, and Cache-Control headers."""
    if isinstance(max_age_seconds, bool) or not isinstance(max_age_seconds, int):
        msg = "max_age_seconds must be an integer."
        raise TypeError(msg)
    if max_age_seconds < 0:
        msg = "max_age_seconds must be non-negative."
        raise ValueError(msg)

    if now_iso is None or not now_iso.strip():
        now = datetime.now(UTC)
    else:
        raw = now_iso.strip()
        if raw.endswith("Z"):
            raw = raw[:-1] + "+00:00"
        try:
            parsed = datetime.fromisoformat(raw)
        except ValueError as exc:
            msg = f"Invalid ISO-8601 timestamp: {now_iso!r}"
            raise ValueError(msg) from exc
        now = parsed.replace(tzinfo=UTC) if parsed.tzinfo is None else parsed.astimezone(UTC)

    expires = now + timedelta(seconds=max_age_seconds)
    date_str = format_datetime(now, usegmt=True)
    expires_str = format_datetime(expires, usegmt=True)
    cache_control = "no-cache" if max_age_seconds == 0 else f"public, max-age={max_age_seconds}"

    return {
        "date": date_str,
        "expires": expires_str,
        "last_modified": date_str,
        "cache_control": cache_control,
    }

"""Core logic for evaluating HTTP If-Modified-Since conditional requests."""

from __future__ import annotations

from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from typing import Any


def _parse_http_date(raw: str, label: str) -> datetime:
    if not isinstance(raw, str) or not raw.strip():
        msg = f"{label} must be a non-empty HTTP-date string."
        raise ValueError(msg)
    try:
        dt = parsedate_to_datetime(raw.strip())
    except (TypeError, ValueError) as exc:
        msg = f"Invalid HTTP-date for {label}: {raw!r}"
        raise ValueError(msg) from exc
    return dt.replace(tzinfo=UTC) if dt.tzinfo is None else dt.astimezone(UTC)


def check_modified(last_modified: str, if_modified_since: str) -> dict[str, Any]:
    """Compare Last-Modified and If-Modified-Since headers."""
    lm = _parse_http_date(last_modified, "last_modified")
    ims = _parse_http_date(if_modified_since, "if_modified_since")
    delta_seconds = int((lm - ims).total_seconds())
    not_modified = lm <= ims
    return {
        "not_modified": not_modified,
        "status_code": 304 if not_modified else 200,
        "delta_seconds": delta_seconds,
    }

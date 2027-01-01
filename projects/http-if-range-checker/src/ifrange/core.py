"""Core logic for evaluating HTTP If-Range conditional requests."""

from __future__ import annotations

from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from typing import Any


def _parse_http_date(raw: str, label: str) -> datetime:
    try:
        dt = parsedate_to_datetime(raw.strip())
    except (TypeError, ValueError) as exc:
        msg = f"Invalid HTTP-date for {label}: {raw!r}"
        raise ValueError(msg) from exc
    return dt.replace(tzinfo=UTC) if dt.tzinfo is None else dt.astimezone(UTC)


def check_if_range(
    if_range: str,
    current_etag: str = "",
    last_modified: str = "",
) -> dict[str, Any]:
    """Evaluate If-Range against current ETag or Last-Modified date."""
    cond = if_range.strip() if isinstance(if_range, str) else ""
    if not cond:
        msg = "if_range must be a non-empty string."
        raise ValueError(msg)

    if cond.lower().startswith("if-range:"):
        cond = cond.split(":", 1)[1].strip()
    if not cond:
        msg = "if_range must be a non-empty string."
        raise ValueError(msg)

    if cond.startswith(('"', "W/")):
        curr = current_etag.strip()
        send_partial = bool(curr) and not cond.startswith("W/") and not curr.startswith("W/") and cond == curr
        return {
            "send_partial": send_partial,
            "status_code": 206 if send_partial else 200,
            "mode": "etag",
        }

    cond_dt = _parse_http_date(cond, "if_range")
    if not last_modified.strip():
        return {"send_partial": False, "status_code": 200, "mode": "date"}
    lm_dt = _parse_http_date(last_modified, "last_modified")
    send_partial = lm_dt == cond_dt
    return {
        "send_partial": send_partial,
        "status_code": 206 if send_partial else 200,
        "mode": "date",
    }

from __future__ import annotations

from datetime import UTC, datetime
from email.utils import format_datetime, parsedate_to_datetime


def _format_result(dt: datetime) -> dict[str, str | int]:
    utc_dt = dt.astimezone(UTC)
    return {
        "http_date": format_datetime(utc_dt, usegmt=True),
        "iso_utc": utc_dt.isoformat().replace("+00:00", "Z"),
        "epoch_s": int(utc_dt.timestamp()),
    }


def to_http_date(iso_or_epoch: str) -> dict[str, str | int]:
    """Convert an ISO-8601 string or numeric epoch seconds to HTTP-date, ISO UTC, and epoch."""
    if not isinstance(iso_or_epoch, str):
        raise ValueError("Input must be a string.")
    raw = iso_or_epoch.strip()
    if not raw:
        raise ValueError("Input cannot be empty.")

    # Try numeric epoch seconds first.
    try:
        epoch = float(raw)
    except ValueError:
        pass
    else:
        try:
            dt = datetime.fromtimestamp(epoch, tz=UTC)
        except (OSError, OverflowError, ValueError) as exc:
            raise ValueError(f"Invalid epoch timestamp: {raw!r}") from exc
        return _format_result(dt)

    # Otherwise parse as ISO-8601.
    iso_candidate = raw[:-1] + "+00:00" if raw.endswith(("Z", "z")) else raw
    try:
        dt = datetime.fromisoformat(iso_candidate)
    except ValueError as exc:
        raise ValueError(f"Invalid ISO-8601 or epoch value: {raw!r}") from exc

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    return _format_result(dt)


def from_http_date(http_date: str) -> dict[str, str | int]:
    """Parse an RFC 7231 / IMF-fixdate string into HTTP-date, ISO UTC, and epoch seconds."""
    if not isinstance(http_date, str):
        raise ValueError("Input must be a string.")
    raw = http_date.strip()
    if not raw:
        raise ValueError("Input cannot be empty.")

    try:
        dt = parsedate_to_datetime(raw)
    except (TypeError, ValueError, IndexError) as exc:
        raise ValueError(f"Invalid HTTP-date: {raw!r}") from exc

    if dt is None:
        raise ValueError(f"Invalid HTTP-date: {raw!r}")
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    return _format_result(dt)

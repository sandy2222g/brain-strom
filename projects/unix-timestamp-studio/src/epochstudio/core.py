"""Pure stdlib Unix epoch and ISO-8601 converter."""

from __future__ import annotations

import math
from datetime import UTC, datetime
from email.utils import format_datetime

_VALID_UNITS = {"auto", "s", "ms"}


def _format_dt(dt_utc: datetime, detected_unit: str) -> dict:
    epoch_s = int(dt_utc.timestamp())
    epoch_ms = round(dt_utc.timestamp() * 1000)
    return {
        "epoch_s": epoch_s,
        "epoch_ms": epoch_ms,
        "iso_utc": dt_utc.isoformat().replace("+00:00", "Z"),
        "rfc2822": format_datetime(dt_utc, usegmt=True),
        "weekday": dt_utc.strftime("%A"),
        "detected_unit": detected_unit,
    }


def from_epoch(value: float, unit: str = "auto") -> dict:
    """Convert a Unix epoch timestamp (``s``, ``ms``, or ``auto``) to UTC formats."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("value must be a number")
    if not math.isfinite(value):
        raise ValueError("value must be finite")
    if unit not in _VALID_UNITS:
        raise ValueError(f"unit must be one of {sorted(_VALID_UNITS)}")

    detected = unit
    if detected == "auto":
        detected = "ms" if abs(value) >= 1e11 else "s"

    seconds = value / 1000.0 if detected == "ms" else float(value)
    try:
        dt_utc = datetime.fromtimestamp(seconds, tz=UTC)
    except (OverflowError, OSError, ValueError) as exc:
        raise ValueError(f"timestamp out of range: {value}") from exc
    return _format_dt(dt_utc, detected)


def from_iso(iso_text: str) -> dict:
    """Parse an ISO-8601 timestamp string (naive strings assumed UTC)."""
    raw = iso_text.strip()
    if not raw:
        raise ValueError("iso_text must not be empty")
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(raw)
    except ValueError as exc:
        raise ValueError(f"invalid ISO-8601 timestamp: {iso_text!r}") from exc

    dt_utc = parsed.replace(tzinfo=UTC) if parsed.tzinfo is None else parsed.astimezone(UTC)
    return _format_dt(dt_utc, "iso")

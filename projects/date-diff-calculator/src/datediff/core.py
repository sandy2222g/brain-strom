"""Pure stdlib date difference and business-day calculator."""

from __future__ import annotations

from datetime import date, timedelta


def diff_dates(start_iso: str, end_iso: str) -> dict:
    """Compute calendar and business day differences between two ISO dates."""
    try:
        start = date.fromisoformat(start_iso.strip())
    except ValueError as exc:
        raise ValueError(f"invalid start date: {start_iso!r}") from exc

    try:
        end = date.fromisoformat(end_iso.strip())
    except ValueError as exc:
        raise ValueError(f"invalid end date: {end_iso!r}") from exc

    delta_days = (end - start).days
    if delta_days > 0:
        direction = "forward"
        low, high = start, end
    elif delta_days < 0:
        direction = "backward"
        low, high = end, start
    else:
        direction = "same"
        low, high = start, end

    abs_days = abs(delta_days)
    weeks, remaining_days = divmod(abs_days, 7)

    business_days = 0
    weekend_days = 0
    for offset in range(1, abs_days + 1):
        current = low + timedelta(days=offset)
        if current.weekday() < 5:
            business_days += 1
        else:
            weekend_days += 1

    return {
        "start": start.isoformat(),
        "end": end.isoformat(),
        "direction": direction,
        "days": abs_days,
        "weeks": weeks,
        "remaining_days": remaining_days,
        "business_days": business_days,
        "weekend_days": weekend_days,
        "hours": abs_days * 24,
    }

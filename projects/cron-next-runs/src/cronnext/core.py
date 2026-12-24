"""Pure stdlib 5-field cron next-run previewer."""

from __future__ import annotations

from datetime import datetime, timedelta


def _parse_field(field: str, min_val: int, max_val: int, name: str) -> set[int]:
    values: set[int] = set()
    for part in field.split(","):
        token = part.strip()
        if not token:
            raise ValueError(f"empty token in {name} field")

        if "/" in token:
            range_part, step_str = token.split("/", 1)
            if not step_str.isdigit():
                raise ValueError(f"invalid step in {name}: {token!r}")
            step = int(step_str)
            if step < 1:
                raise ValueError(f"step must be >= 1 in {name}: {token!r}")
        else:
            range_part = token
            step = 1

        if range_part == "*":
            start, end = min_val, max_val
        elif "-" in range_part:
            lo_str, hi_str = range_part.split("-", 1)
            if not lo_str.isdigit() or not hi_str.isdigit():
                raise ValueError(f"invalid range in {name}: {token!r}")
            start, end = int(lo_str), int(hi_str)
        elif range_part.isdigit():
            start = int(range_part)
            end = max_val if "/" in token else start
        else:
            raise ValueError(f"invalid value in {name}: {token!r}")

        if start < min_val or end > max_val or start > end:
            raise ValueError(f"value out of range in {name}: {token!r}")
        values.update(range(start, end + 1, step))

    return values


def next_runs(expr: str, start_iso: str, count: int = 5) -> dict:
    """Compute the next ``count`` timestamps matching a 5-field cron expression."""
    if isinstance(count, bool) or not isinstance(count, int) or count < 1 or count > 25:
        raise ValueError("count must be an integer between 1 and 25")

    raw_expr = expr.strip()
    fields = raw_expr.split()
    if len(fields) != 5:
        raise ValueError("cron expression must have exactly 5 fields")

    minutes = _parse_field(fields[0], 0, 59, "minute")
    hours = _parse_field(fields[1], 0, 23, "hour")
    days = _parse_field(fields[2], 1, 31, "day")
    months = _parse_field(fields[3], 1, 12, "month")
    raw_weekdays = _parse_field(fields[4], 0, 7, "weekday")
    # Cron uses 0 or 7 for Sunday; Python's weekday() uses Mon=0..Sun=6.
    weekdays = {(w - 1) % 7 for w in raw_weekdays}

    iso_clean = start_iso.strip().removesuffix("Z")
    try:
        current = datetime.fromisoformat(iso_clean).replace(second=0, microsecond=0, tzinfo=None)
    except ValueError as exc:
        raise ValueError(f"invalid start_iso: {start_iso!r}") from exc

    start_formatted = current.strftime("%Y-%m-%dT%H:%M:00")
    current += timedelta(minutes=1)

    runs: list[str] = []
    limit = current + timedelta(days=366 * 4)
    while len(runs) < count and current <= limit:
        if current.month not in months:
            if current.month == 12:
                current = current.replace(year=current.year + 1, month=1, day=1, hour=0, minute=0)
            else:
                current = current.replace(month=current.month + 1, day=1, hour=0, minute=0)
            continue
        if current.day not in days or current.weekday() not in weekdays:
            current = (current + timedelta(days=1)).replace(hour=0, minute=0)
            continue
        if current.hour not in hours:
            current = (current + timedelta(hours=1)).replace(minute=0)
            continue
        if current.minute in minutes:
            runs.append(current.strftime("%Y-%m-%dT%H:%M:00"))
        current += timedelta(minutes=1)

    return {"expression": raw_expr, "start": start_formatted, "runs": runs}

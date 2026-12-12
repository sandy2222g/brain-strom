"""Interval and rolling 24 h cap logic for one person's doses. Not medical advice."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

WINDOW = timedelta(hours=24)
MAX_BACKDATE = timedelta(days=30)


class DoseError(ValueError):
    """Invalid medicine or dose input."""


@dataclass
class Medicine:
    id: int
    name: str
    min_interval_h: float
    max_per_24h: int
    doses: list[datetime] = field(default_factory=list)


def make_medicine(mid: int, name: str, min_interval_h: float, max_per_24h: int) -> Medicine:
    name = name.strip()
    if not 1 <= len(name) <= 60:
        raise DoseError("name must be 1 to 60 characters")
    if not 0 < min_interval_h <= 72:
        raise DoseError("min_interval_h must be greater than 0 and at most 72")
    if not 1 <= max_per_24h <= 24:
        raise DoseError("max_per_24h must be from 1 to 24")
    return Medicine(mid, name, float(min_interval_h), int(max_per_24h))


def as_utc(t: datetime) -> datetime:
    if t.tzinfo is None:
        raise DoseError("timestamp must include a timezone offset")
    return t.astimezone(timezone.utc)


def doses_in_window(doses: list[datetime], at: datetime) -> int:
    """Doses in the 24 h that end at `at` (exclusive start, inclusive end)."""
    return sum(1 for d in doses if at - WINDOW < d <= at)


def next_safe_at(med: Medicine, now: datetime) -> datetime:
    """Earliest time >= now that respects both the minimum interval and the 24 h cap."""
    interval = timedelta(hours=med.min_interval_h)
    last = max(med.doses, default=None)
    candidates = {now}
    for d in med.doses:
        candidates.add(d + interval)
        candidates.add(d + WINDOW)
    for c in sorted(candidates):
        if c < now:
            continue
        if last is not None and c - last < interval:
            continue
        if doses_in_window(med.doses, c) < med.max_per_24h:
            return c
    raise DoseError("no safe time found")  # unreachable: every dose leaves the window


def status(med: Medicine, now: datetime) -> dict[str, object]:
    nxt = next_safe_at(med, now)
    in_window = doses_in_window(med.doses, now)
    return {
        "next_safe_at": nxt.isoformat(),
        "safe_now": nxt == now,
        "seconds_until_safe": max(0, int((nxt - now).total_seconds())),
        "doses_24h": in_window,
        "remaining_24h": max(0, med.max_per_24h - in_window),
    }


def log_dose(med: Medicine, when: datetime, now: datetime) -> list[str]:
    """Record a dose. Returns warnings; the dose is kept even when a warning is raised."""
    if when > now:
        raise DoseError("dose time cannot be in the future")
    if when < now - MAX_BACKDATE:
        raise DoseError("dose time cannot be more than 30 days ago")
    warnings: list[str] = []
    earlier = [d for d in med.doses if d <= when]
    if earlier:
        gap = when - max(earlier)
        if gap < timedelta(hours=med.min_interval_h):
            hours = gap.total_seconds() / 3600
            warnings.append(
                f"Only {hours:.1f} h since the previous dose; the minimum is {med.min_interval_h:g} h."
            )
    count = doses_in_window(med.doses, when)
    if count >= med.max_per_24h:
        warnings.append(f"{count} doses already in the 24 h up to this time; the limit is {med.max_per_24h}.")
    med.doses.append(when)
    med.doses.sort()
    return warnings


class Store:
    """In-memory medicine list. Resets on restart."""

    def __init__(self) -> None:
        self._meds: dict[int, Medicine] = {}
        self._next = 1

    def add(self, name: str, min_interval_h: float, max_per_24h: int) -> Medicine:
        med = make_medicine(self._next, name, min_interval_h, max_per_24h)
        self._meds[med.id] = med
        self._next += 1
        return med

    def get(self, mid: int) -> Medicine | None:
        return self._meds.get(mid)

    def all(self) -> list[Medicine]:
        return sorted(self._meds.values(), key=lambda m: m.id)


def seed_demo(store: Store, now: datetime) -> None:
    """Two invented medicines so the page is not empty on first load."""
    pain = store.add("Example painkiller (invented)", 6, 4)
    pain.doses = [now - timedelta(hours=13), now - timedelta(hours=2)]
    anti = store.add("Example antibiotic (invented)", 8, 3)
    anti.doses = [now - timedelta(hours=9), now - timedelta(hours=1)]

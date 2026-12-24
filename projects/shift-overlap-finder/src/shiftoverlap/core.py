from __future__ import annotations


class OverlapError(ValueError):
    """Invalid shift member input."""


def find_overlap(members: list[dict[str, object]]) -> dict[str, object]:
    if not members:
        raise OverlapError("members must not be empty")
    sets: list[set[int]] = []
    for m in members:
        tz = int(m["tz_offset"])  # type: ignore[arg-type]
        start = int(m["start"])  # type: ignore[arg-type]
        end = int(m["end"])  # type: ignore[arg-type]
        if not (-12 <= tz <= 14) or not (0 <= start < 24) or not (0 < end <= 24) or start >= end:
            raise OverlapError("invalid timezone or working hours")
        hours = {(h - tz) % 24 for h in range(start, end)}
        sets.append(hours)
    common = sorted(set.intersection(*sets))
    return {"utc_hours": common, "count": len(common), "best_slot": common[0] if common else None}

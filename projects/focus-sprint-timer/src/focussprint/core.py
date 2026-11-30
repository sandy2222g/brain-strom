"""Pure schedule logic for focus sprints. Standard library only."""

from __future__ import annotations


def _require_positive(name: str, value: int) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise ValueError(f"{name} must be an integer >= 1, got {value!r}")


def build_schedule(
    total_min: int,
    work_min: int = 25,
    short_min: int = 5,
    long_min: int = 15,
    sprints_per_long: int = 4,
) -> list[dict]:
    """Return blocks of work and breaks that fit within total_min minutes.

    Each block is {"kind": "work"|"short"|"long", "minutes": int, "start": int}.
    A long break follows every sprints_per_long-th work block instead of a
    short break. No break follows the final block. Scheduling stops before the
    next block would exceed total_min; the last block is never cut.
    """
    _require_positive("total_min", total_min)
    _require_positive("work_min", work_min)
    _require_positive("short_min", short_min)
    _require_positive("long_min", long_min)
    _require_positive("sprints_per_long", sprints_per_long)

    schedule: list[dict] = []
    elapsed = 0
    sprints_done = 0

    while True:
        # Next work block.
        if elapsed + work_min > total_min:
            break
        schedule.append({"kind": "work", "minutes": work_min, "start": elapsed})
        elapsed += work_min
        sprints_done += 1

        # Decide the break that would follow this sprint.
        if sprints_done % sprints_per_long == 0:
            brk_kind, brk_min = "long", long_min
        else:
            brk_kind, brk_min = "short", short_min

        # Only add a break if it fits and another work block could follow.
        if elapsed + brk_min + work_min > total_min:
            break
        schedule.append({"kind": brk_kind, "minutes": brk_min, "start": elapsed})
        elapsed += brk_min

    return schedule


def total_work(schedule: list[dict]) -> int:
    """Sum of minutes across work blocks."""
    return sum(item["minutes"] for item in schedule if item["kind"] == "work")

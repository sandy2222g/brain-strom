# focus-sprint-timer

A pomodoro-style schedule builder. Give it a total time budget and it lays out
work sprints, short breaks, and a long break after every N sprints.

## What it does

- `build_schedule(total_min, work_min=25, short_min=5, long_min=15, sprints_per_long=4)`
  returns a list of blocks: `{"kind": "work"|"short"|"long", "minutes": int, "start": int}`.
  `start` is minutes from 0.
- A long break follows every `sprints_per_long`-th work sprint. No break follows the final block.
- Scheduling stops before a block would push past `total_min`. The last block is never cut.
- `total_work(schedule)` sums the minutes of work blocks.
- Invalid values (any length or count below 1) raise `ValueError`.

The core logic is pure Python with no dependencies.

## Browser UI

Open `static/index.html` in a browser. Enter total minutes and the sprint, short
break, and long break lengths. The schedule appears with start times and total work time.
The page has no external requests and follows the system light/dark setting.

## Running tests

```
cd projects/focus-sprint-timer
PYTHONPATH=src python -m pytest -q
```

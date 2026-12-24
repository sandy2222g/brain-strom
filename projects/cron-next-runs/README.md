# Cron Next Runs

Preview the next `N` execution timestamps for a standard 5-field cron expression (`minute hour day month weekday`).

## Run

```bash
PYTHONPATH=src uvicorn cronnext.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

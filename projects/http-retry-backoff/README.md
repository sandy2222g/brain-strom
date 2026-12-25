# HTTP Retry Backoff

Calculate `fixed`, `linear`, and `exponential` retry backoff delay schedules with a configurable `max_ms` cap and total wait time.

## Run

```bash
PYTHONPATH=src uvicorn retrybackoff.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

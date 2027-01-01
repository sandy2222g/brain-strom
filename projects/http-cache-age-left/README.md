# http-cache-age-left

Standalone HTTP cache freshness and remaining age calculator with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn cacheleft.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

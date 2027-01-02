# http-header-filter

Standalone HTTP header include/exclude filter with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn hdrfilt.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

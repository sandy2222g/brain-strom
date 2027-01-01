# http-cors-preflight

Standalone HTTP CORS preflight checker with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn preflight.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

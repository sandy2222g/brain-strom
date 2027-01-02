# http-cors-simple-check

Standalone HTTP CORS simple request checker with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corssimple.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

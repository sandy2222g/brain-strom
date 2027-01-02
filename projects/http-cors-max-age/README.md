# http-cors-max-age

Standalone HTTP `Access-Control-Max-Age` header builder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corsmaxage.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

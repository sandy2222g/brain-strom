# http-cors-allow-methods

Standalone HTTP `Access-Control-Allow-Methods` builder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corsmethods.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

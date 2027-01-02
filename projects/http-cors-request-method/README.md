# http-cors-request-method

Standalone HTTP `Access-Control-Request-Method` checker with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corsreqmeth.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# http-cors-request-headers

Standalone HTTP `Access-Control-Request-Headers` checker with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corsreqhdr.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

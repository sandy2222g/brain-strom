# http-cors-expose-headers

Standalone HTTP `Access-Control-Expose-Headers` builder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corexpose.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

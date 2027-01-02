# http-cors-allow-credentials

Standalone HTTP `Access-Control-Allow-Credentials` validator with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corscreds.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

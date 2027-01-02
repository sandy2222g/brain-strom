# http-cors-allow-headers

Standalone HTTP `Access-Control-Allow-Headers` builder with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corsheaders.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

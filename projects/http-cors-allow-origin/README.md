# http-cors-allow-origin

Standalone HTTP `Access-Control-Allow-Origin` matcher with a FastAPI backend and single-file web UI.

## Run

```bash
PYTHONPATH=src uvicorn corsorig.api:app --reload
```

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

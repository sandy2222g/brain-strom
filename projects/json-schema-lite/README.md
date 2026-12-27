# JSON Schema Lite

Lightweight pure-stdlib JSON Schema validator with a FastAPI API and single-page UI.

## Run

```bash
PYTHONPATH=src uvicorn jschemalite.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

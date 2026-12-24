# Env Diff Checker

Compare two `.env` files to inspect added, removed, changed, unchanged, duplicate, and empty keys.

## Run

```bash
PYTHONPATH=src uvicorn envdiff.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

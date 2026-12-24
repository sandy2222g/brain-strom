# Duplicate Line Finder

Detect duplicate lines, inspect frequency counts, and produce order-preserving deduplicated output.

## Run

```bash
PYTHONPATH=src uvicorn duplines.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

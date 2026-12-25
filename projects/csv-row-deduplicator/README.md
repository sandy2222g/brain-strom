# CSV Row Deduplicator

Deduplicate CSV rows by full row or by selected key columns (preserving first-seen order), with optional case-insensitive matching.

## Run

```bash
PYTHONPATH=src uvicorn csvdedup.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

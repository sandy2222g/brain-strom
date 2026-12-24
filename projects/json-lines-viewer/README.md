# JSON Lines Viewer

Parse and validate JSON Lines (JSONL/NDJSON), report per-line errors, inspect union keys in a table, and copy the resulting JSON array.

## Run

```bash
PYTHONPATH=src uvicorn jsonlview.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

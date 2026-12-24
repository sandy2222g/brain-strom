# Text Column Aligner

Vertically align assignments, config entries, or colon-separated lines around a chosen delimiter while preserving non-matching lines.

## Run

```bash
PYTHONPATH=src uvicorn colalign.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

# JSON Diff Viewer

Recursively compare two JSON values and report added, removed, and changed paths (distinguishing booleans from integers).

## Run

```bash
PYTHONPATH=src uvicorn jsondiff.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

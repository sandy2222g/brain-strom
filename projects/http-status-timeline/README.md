# HTTP Status Timeline

Analyze lists of HTTP status codes (`100`–`599`) for class distribution (`1xx`–`5xx`), overall error rate, 5xx rate, and top status codes.

## Run

```bash
PYTHONPATH=src uvicorn statustl.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

# HTTP ETag Checker

Validate and compare HTTP `ETag` values against `If-None-Match` headers using RFC 9110 weak or strong comparison, including `*` wildcard support.

## Run

```bash
PYTHONPATH=src uvicorn etagchk.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

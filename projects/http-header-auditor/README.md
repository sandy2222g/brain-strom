# HTTP Header Auditor

Audit raw HTTP response headers for recommended security headers and info-leaking headers.

## Run

```bash
PYTHONPATH=src uvicorn hdraudit.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

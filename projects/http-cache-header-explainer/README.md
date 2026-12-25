# HTTP Cache Header Explainer

Parse HTTP `Cache-Control` response or request headers into structured directives, `max-age`, cacheability status, and plain-English explanations.

## Run

```bash
PYTHONPATH=src uvicorn cacheexpl.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

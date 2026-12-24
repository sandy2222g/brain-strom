# HTTP Status Lookup

Lookup and search standard HTTP status codes, phrases, categories, and descriptions using Python's `http.HTTPStatus`.

## Run

```bash
PYTHONPATH=src uvicorn httpstatus.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

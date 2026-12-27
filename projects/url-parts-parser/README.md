# URL Parts Parser

Break down URLs into `scheme`, `username`, `password`, `hostname`, `port`, `origin`, `path`, `query`, `fragment`, and decoded query parameters.

## Run

```bash
PYTHONPATH=src uvicorn urlparts.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

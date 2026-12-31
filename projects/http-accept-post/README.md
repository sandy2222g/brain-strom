# HTTP Accept-Post Header Parser

Parse HTTP `Accept-Post` response headers into deduplicated media types and detect JSON support.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn accpost.api:app --reload
```

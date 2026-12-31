# HTTP Timing-Allow-Origin Parser

Parse HTTP `Timing-Allow-Origin` response headers into deduplicated origins and detect wildcard `*`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn taoheader.api:app --reload
```

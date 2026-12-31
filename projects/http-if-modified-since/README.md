# HTTP If-Modified-Since Checker

Evaluate `Last-Modified` against `If-Modified-Since` HTTP-date headers to determine `304 Not Modified` vs `200 OK`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn imsdate.api:app --reload
```

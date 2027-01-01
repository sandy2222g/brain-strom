# HTTP If-Unmodified-Since Checker

Evaluate `Last-Modified` against `If-Unmodified-Since` HTTP-date headers to determine `200 OK` vs `412 Precondition Failed`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn iunsdate.api:app --reload
```

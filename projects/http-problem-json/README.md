# HTTP Problem JSON Builder

Build RFC 9457 `application/problem+json` error payloads with automatic HTTP status titles.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn probjson.api:app --reload
```

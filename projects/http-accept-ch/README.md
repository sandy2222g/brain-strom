# HTTP Accept-CH Builder

Validate, deduplicate, and format standard HTTP Client Hints into an `Accept-CH` header.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn acceptch.api:app --reload
```

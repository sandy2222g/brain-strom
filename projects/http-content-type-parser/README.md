# HTTP Content-Type Parser

Parse HTTP `Content-Type` headers into `media_type`, `type`, `subtype`, `charset`, and parameter map.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn ctypeparse.api:app --reload
```

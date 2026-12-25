# HTTP Date Header Generator

Generate RFC 7231 HTTP `Date`, `Expires`, `Last-Modified`, and `Cache-Control` headers from an optional ISO-8601 timestamp and `max-age`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn datehdr.api:app --reload
```

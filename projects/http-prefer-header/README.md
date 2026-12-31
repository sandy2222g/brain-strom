# HTTP Prefer Header Parser

Parse RFC 7240 HTTP `Prefer` request headers (`respond-async`, `return=representation`, `wait=10`, etc.).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn prefhdr.api:app --reload
```

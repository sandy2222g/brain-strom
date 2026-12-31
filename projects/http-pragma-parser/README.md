# HTTP Pragma Header Parser

Parse legacy HTTP `Pragma` headers, deduplicate directives, and suggest the `Cache-Control` equivalent.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn pragmahdr.api:app --reload
```

# HTTP Digest Header Calculator

Compute HTTP `Digest` headers (`sha-256=<b64>` or `sha-512=<b64>`) for UTF-8 content.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn digesthdr.api:app --reload
```

# HTTP Content-Encoding Parser

Parse HTTP `Content-Encoding` headers, detect compression, and flag unknown codings.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn cencparse.api:app --reload
```

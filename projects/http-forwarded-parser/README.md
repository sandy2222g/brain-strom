# HTTP Forwarded Parser

Parse RFC 7239 `Forwarded` HTTP headers into structured proxy hop lists with client IP, proto, and host extraction.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn fwdparse.api:app --reload
```

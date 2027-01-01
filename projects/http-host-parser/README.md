# HTTP Host Header Parser

Parse HTTP `Host` headers into `hostname`, optional `port`, and `is_ipv6` (supports bracketed IPv6 like `[::1]:8080`).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn hostparse.api:app --reload
```

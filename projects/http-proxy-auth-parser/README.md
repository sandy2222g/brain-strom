# HTTP Proxy-Authenticate Parser

Parse HTTP `Proxy-Authenticate` challenge headers into `scheme`, `realm`, and parameter map.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn proxyauth.api:app --reload
```

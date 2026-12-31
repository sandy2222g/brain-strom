# HTTP WWW-Authenticate Parser

Parse HTTP `WWW-Authenticate` challenge headers into `scheme`, `realm`, and parameter map.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn wwwauth.api:app --reload
```

# HTTP Proxy-Authorization Builder

Build HTTP Basic `Proxy-Authorization` headers from username and password.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn pxyauth.api:app --reload
```

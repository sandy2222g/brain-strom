# HTTP Location Resolver

Resolve relative or absolute HTTP `Location` redirect headers against a base URL.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn locresolve.api:app --reload
```

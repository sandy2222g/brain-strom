# HTTP Authorization Parser

Inspect HTTP `Authorization` headers (`Basic`, `Bearer`, JWT-shaped tokens, and custom schemes) while masking Basic passwords.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn authparse.api:app --reload
```

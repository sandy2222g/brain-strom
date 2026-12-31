# HTTP From Header Validator

Validate HTTP `From` request headers containing an email address and extract its domain.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn fromhdr.api:app --reload
```

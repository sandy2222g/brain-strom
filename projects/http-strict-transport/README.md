# HTTP Strict-Transport-Security Builder

Build `Strict-Transport-Security` (HSTS) headers and check preload eligibility.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn hststool.api:app --reload
```

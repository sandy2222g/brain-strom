# HTTP Expect Header Checker

Inspect HTTP `Expect` request headers (`100-continue` vs unrecognized expectations returning `417 Expectation Failed`).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn exphdr.api:app --reload
```

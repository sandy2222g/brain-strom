# JSON Pointer Eval

Evaluate RFC 6901 JSON Pointer expressions against JSON values.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn jptreval.api:app --reload
```

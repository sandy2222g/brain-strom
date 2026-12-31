# HTTP Max-Forwards Stepper

Simulate HTTP `Max-Forwards` hop decrementing for `TRACE` and `OPTIONS` proxy requests.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn maxfwd.api:app --reload
```

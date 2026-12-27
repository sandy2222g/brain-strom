# HTTP CSP Builder

Build `Content-Security-Policy` (or `Content-Security-Policy-Report-Only`) headers and warn on risky sources.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn cspbuild.api:app --reload
```

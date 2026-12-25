# HTTP Permissions-Policy Builder

Build `Permissions-Policy` HTTP headers using `none` (`()`), `self` (`(self)`), or `all` (`*`) per browser feature.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn permpol.api:app --reload
```

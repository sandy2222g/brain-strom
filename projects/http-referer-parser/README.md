# HTTP Referer Header Parser

Parse HTTP `Referer` request headers into `url`, `origin`, `host`, `path`, and `has_query`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn refparse.api:app --reload
```

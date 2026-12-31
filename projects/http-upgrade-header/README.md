# HTTP Upgrade Header Parser

Parse HTTP `Upgrade` headers into structured protocol name/version entries and detect `websocket` and `h2c`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn upghdr.api:app --reload
```

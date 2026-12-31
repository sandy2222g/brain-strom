# HTTP Server-Timing Header Parser

Parse HTTP `Server-Timing` headers into structured metric entries with durations and descriptions.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn srvtiming.api:app --reload
```

# HTTP Link Header Parser

Parse HTTP `Link` headers (RFC 8288) into structured link entries and a `rel` lookup map.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn httplink.api:app --reload
```

# HTTP Via Header Parser

Parse HTTP `Via` proxy chain headers into structured hops (`protocol`, `received_by`, optional `comment`).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn viahdr.api:app --reload
```

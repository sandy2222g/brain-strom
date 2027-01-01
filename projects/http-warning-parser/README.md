# HTTP Warning Header Parser

Parse HTTP `Warning` headers (`<code> <agent> "<text>" ["<date>"]`) into structured JSON.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn warnparse.api:app --reload
```

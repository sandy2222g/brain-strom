# HTTP Accept-Language Negotiator

Parse HTTP `Accept-Language` headers with quality weights and pick the best matching available language tag.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn acceptlang.api:app --reload
```

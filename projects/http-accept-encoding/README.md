# HTTP Accept-Encoding Negotiator

Parse HTTP `Accept-Encoding` headers with quality weights and pick the best matching encoding.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn acceptenc.api:app --reload
```

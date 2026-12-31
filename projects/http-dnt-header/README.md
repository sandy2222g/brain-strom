# HTTP DNT Header Parser

Parse HTTP `DNT` (Do Not Track) request headers (`0` or `1`).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn dnthdr.api:app --reload
```

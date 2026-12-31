# HTTP TE Header Parser

Parse HTTP `TE` request headers with optional quality weights and detect `trailers`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn tehdr.api:app --reload
```

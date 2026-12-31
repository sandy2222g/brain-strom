# JSON Value Extract

Recursively find and collect all values matching a given key across nested JSON objects and arrays.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn jvalext.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"data": {...}, "key": "id"}` -> `{"key", "count", "values"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

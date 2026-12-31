# Text Extract JSON Keys

Parse a JSON document and recursively collect all object keys, optionally deduplicating while preserving first-seen order.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extjkeys.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"raw_json": "...", "unique": true}` -> `{"keys", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

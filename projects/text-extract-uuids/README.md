# Text Extract UUIDs

Extract canonical UUID strings from plain text, validated with Python's `uuid.UUID`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extuuid.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"uuids", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

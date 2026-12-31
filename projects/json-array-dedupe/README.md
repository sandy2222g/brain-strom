# JSON Array Dedupe

Deduplicate a JSON array while preserving first-seen order. Deduplicates by canonical JSON value by default, or by a specified object `key` for arrays of objects.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn jarrdedup.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /dedupe` — body `{"items": [...], "key": null}` -> `{"result", "original_count", "unique_count", "removed_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

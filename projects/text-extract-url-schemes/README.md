# Text Extract URL Schemes

Extract `scheme://...` URLs from plain text and count occurrences per lowercased scheme.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn urlscheme.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"schemes": {...}, "total": int}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

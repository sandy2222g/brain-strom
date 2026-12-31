# Text Extract Emails

Extract email addresses and unique domains from plain text, with optional case-insensitive deduplication.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extemail.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"emails", "count", "domains"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# Text Extract Email TLDs

Extract email addresses from plain text and count occurrences per lowercased top-level domain (e.g. `com`, `org`, `io`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn emailtld.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"tlds": {...}, "total": int}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

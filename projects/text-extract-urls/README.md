# Text Extract URLs

Extract `http://` and `https://` URLs and unique hostnames from plain text, stripping trailing punctuation (`.,;:)`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn exturl.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"urls", "count", "hosts"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

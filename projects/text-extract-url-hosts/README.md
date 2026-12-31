# Text Extract URL Hosts

Extract `http://` and `https://` URLs from plain text and count occurrences per hostname (sorted by count descending, then hostname ascending).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn urlhosts.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"hosts": [{"host", "count"}], "total_urls", "unique_hosts"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

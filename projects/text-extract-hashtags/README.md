# Text Extract Hashtags

Extract `#hashtag` tokens from plain text (ignoring numeric-only tags like `#123`), with options to lowercase and deduplicate.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn exthash.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "lowercase": false, "unique": true}` -> `{"tags", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

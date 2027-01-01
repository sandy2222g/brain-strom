# Text Extract Hashtag Count

Extract `#hashtag` tokens from plain text (ignoring numeric-only tags and URL fragments), lowercase them, and count occurrences sorted by frequency descending then tag ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn hashcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"tag", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

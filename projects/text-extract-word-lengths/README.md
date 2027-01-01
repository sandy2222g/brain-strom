# Text Extract Word Lengths

Compute a word-length histogram for alphanumeric words in plain text, along with `total_words`, `avg_length`, and `max_length`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn wordlen.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /histogram` — body `{"text": "..."}` -> `{"histogram": {...}, "total_words", "avg_length", "max_length"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

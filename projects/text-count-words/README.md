# Text Word Counter

Count total words, unique words (case-insensitive), longest word, and average word length with a configurable `min_length` filter.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn wordcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "...", "min_length": 1}` -> `{"total_words", "unique_words", "longest_word", "avg_length"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

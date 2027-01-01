# Text Extract Sentence Lengths

Split prose on `.`, `!`, and `?` and analyze word counts per sentence (`sentence_count`, `min_words`, `max_words`, `avg_words`, `word_counts`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn sentlen.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /analyze` — body `{"text": "..."}` -> `{"sentence_count", "min_words", "max_words", "avg_words", "word_counts"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

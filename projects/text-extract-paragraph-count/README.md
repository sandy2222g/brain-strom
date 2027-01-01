# Text Extract Paragraph Count

Split text on one or more blank lines and report `paragraph_count`, per-paragraph `word_counts`, and `avg_words`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn paracnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"paragraph_count", "word_counts", "avg_words"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

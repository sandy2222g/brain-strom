# Text Sentence Splitter

Split prose into sentences on `.`, `!`, and `?` while preserving common abbreviations (`Mr.`, `Mrs.`, `Dr.`, `Ms.`, `e.g.`, `i.e.`, `etc.`, `vs.`) and decimal numbers (`3.14`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn sentsplit.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /split` — body `{"text": "..."}` -> `{"count", "sentences", "avg_words"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

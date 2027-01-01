# Text Extract Lexical Diversity

Compute total words, unique words, type-token ratio (`unique / total`), and hapax legomena count (words occurring exactly once).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn wordratio.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /analyze` — body `{"text": "..."}` -> `{"total_words", "unique_words", "ratio", "hapax_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

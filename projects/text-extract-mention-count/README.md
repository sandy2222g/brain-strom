# Text Extract Mention Count

Extract `@username` mentions from plain text (ignoring email addresses), lowercase them, and count occurrences sorted by frequency descending then mention ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn mentcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"mention", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

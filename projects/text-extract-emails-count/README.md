# Text Extract Emails Count

Extract email addresses from text, normalize to lowercase, and count occurrences sorted by frequency descending then email ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn emailcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"email", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

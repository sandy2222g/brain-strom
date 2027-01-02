# Text Extract Uppercase / Lowercase Count

Count uppercase vs lowercase letters in plain text and compute `upper_pct` (0.0 when no letters are present).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn casecnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"total_letters", "uppercase", "lowercase", "upper_pct"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# Text Extract HTTP Status Code Count

Extract valid 3-digit HTTP status codes (validated via `http.HTTPStatus`) from logs or text and count occurrences sorted by frequency descending then code ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn httpcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"code", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

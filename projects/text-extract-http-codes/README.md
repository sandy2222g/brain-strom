# Text Extract HTTP Status Codes

Extract valid HTTP status codes (100–599, validated via `http.HTTPStatus`) from logs or text and summarize counts by class (`1xx`–`5xx`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn exthttp.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "..."}` -> `{"codes": [...], "count": int, "by_class": {...}}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

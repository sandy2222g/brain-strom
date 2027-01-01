# Text Extract ASCII Ratio

Count ASCII vs non-ASCII characters in plain text and compute `ascii_pct` (100.0 for empty text).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn asciirat.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /analyze` — body `{"text": "..."}` -> `{"total", "ascii_count", "non_ascii_count", "ascii_pct"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

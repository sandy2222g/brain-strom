# Text Extract Line Lengths

Analyze line lengths across multiline text, reporting `line_count`, `min_length`, `max_length`, `avg_length`, and the per-line `lengths` array.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn linelen.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /analyze` — body `{"text": "..."}` -> `{"line_count", "min_length", "max_length", "avg_length", "lengths"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

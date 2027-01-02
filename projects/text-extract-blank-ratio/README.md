# Text Extract Blank Line Ratio

Count total lines, blank lines, and non-blank lines in multiline text and compute `blank_pct` (0.0 for empty input).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn blankrat.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /analyze` — body `{"text": "..."}` -> `{"total_lines", "blank_lines", "non_blank_lines", "blank_pct"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

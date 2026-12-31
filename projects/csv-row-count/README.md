# CSV Row Count

Count total rows, data rows, column count, and header names in a CSV document.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn csvcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"csv_text": "...", "has_header": true}` -> `{"rows", "data_rows", "cols", "headers"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

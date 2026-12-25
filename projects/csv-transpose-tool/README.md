# CSV Transpose Tool

Transpose CSV rows into columns (and vice versa), padding ragged rows with empty strings.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn csvtrans.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /transpose` — body `{"csv_text": "..."}` -> `{"csv", "original_rows", "original_cols", "rows", "cols"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

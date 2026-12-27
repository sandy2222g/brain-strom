# CSV Column Dropper

Remove one or more columns from a CSV document while validating column names and preventing removal of all columns.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn csvdrop.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /drop` — body `{"csv_text": "...", "columns": ["col1"]}` -> `{"csv", "dropped", "remaining", "rows"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

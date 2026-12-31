# CSV Column Merge

Merge multiple CSV columns into a single new column using a configurable separator, optionally dropping the original columns.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn csvmerge.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /merge` — body `{"csv_text": "...", "columns": ["a", "b"], "new_column": "ab", "separator": " ", "drop_originals": false}` -> `{"csv", "rows", "columns"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# Markdown Table to CSV

Convert GitHub Flavored Markdown (GFM) pipe tables into CSV.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn mdtblcsv.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /convert` — body `{"markdown_text": "..."}` -> `{"csv", "rows", "cols"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

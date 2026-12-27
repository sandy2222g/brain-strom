# CSV Delimiter Converter

Convert CSV/TSV/delimited text between `comma`, `tab`, `semicolon`, `pipe`, or any single-character delimiter while preserving quoted fields.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn csvdelim.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /convert` — body `{"text": "...", "from_delim": ",", "to_delim": "\t"}` -> `{"output", "rows", "cols"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

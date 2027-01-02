# Text Extract BOM Check

Detect leading and embedded UTF-8 Byte Order Mark (`\ufeff` / U+FEFF) characters in text and return a cleaned `stripped` version.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn bomchk.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /check` — body `{"text": "..."}` -> `{"has_leading_bom", "bom_count", "stripped"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

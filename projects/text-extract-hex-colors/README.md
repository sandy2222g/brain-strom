# Text Extract Hex Colors

Extract `#rgb` and `#rrggbb` hex color tokens from CSS or plain text and normalize them to lowercase `#rrggbb`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn exthex.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI with color swatches
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"colors", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

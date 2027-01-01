# Text Extract Hex Color Count

Extract `#rgb` and `#rrggbb` hex color codes from CSS or plain text, normalize to lowercase `#rrggbb`, and count occurrences sorted by frequency descending then color ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn hexcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI with color swatches
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"color", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

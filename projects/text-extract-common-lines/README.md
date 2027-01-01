# Text Extract Common Lines

Compare two multiline texts and find `common`, `only_left`, and `only_right` lines (preserving first-seen order, with optional `ignore_case`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn comlines.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /compare` — body `{"left": "...", "right": "...", "ignore_case": false}` -> `{"common", "only_left", "only_right", "common_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# Text Line Filter

Filter lines from multiline text using `contains`, `startswith`, `endswith`, or `regex` matching, with options to invert the match or ignore case.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn linefilt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /filter` — body `{"text": "...", "pattern": "...", "mode": "contains", "invert": false, "ignore_case": true}` -> `{"output", "matched_count", "total_lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

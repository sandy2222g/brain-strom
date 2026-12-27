# Text Line Numberer

Add line numbers to multiline text with configurable starting index, separator, zero/space padding, and optional blank-line skipping.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn linenum.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /number` — body `{"text": "...", "start": 1, "separator": ": ", "pad": true, "skip_blank": false}` -> `{"output", "numbered_count", "total_lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

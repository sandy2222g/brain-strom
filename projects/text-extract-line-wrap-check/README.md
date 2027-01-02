# Text Extract Line Wrap Check

Check multiline text for lines exceeding `max_width` characters, reporting 1-based line numbers and lengths.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn wrapchk.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /check` — body `{"text": "...", "max_width": 80}` -> `{"ok", "max_width", "longest_line", "violations"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

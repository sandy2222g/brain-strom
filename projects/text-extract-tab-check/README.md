# Text Extract Tab Check

Detect literal tab characters (`\t`) in multiline text and report `has_tabs`, `tab_count`, and 1-based line numbers containing tabs.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn tabchk.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /check` — body `{"text": "..."}` -> `{"has_tabs", "tab_count", "lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

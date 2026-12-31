# Text Extract Markdown Todos

Extract Markdown checklist items (`- [ ]`, `- [x]`, `* [ ]`, `* [x]`) and report open vs done counts.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extmdtodo.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "only_open": false}` -> `{"items", "total", "open_count", "done_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

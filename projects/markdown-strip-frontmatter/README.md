# Markdown Strip Frontmatter

Remove leading YAML frontmatter (`--- ... ---`) blocks from Markdown documents.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn mdstripfm.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /strip` — body `{"text": "..."}` -> `{"body", "stripped", "removed_lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# Markdown Heading Slugger

Convert Markdown headings into GitHub-style URL slugs and anchors, automatically deduplicating repeated headings with `-1`, `-2`, ... suffixes.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn mdslugger.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /slugify` — body `{"text": "..."}` -> `{"items": [{"heading", "slug", "anchor"}], "count": int}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

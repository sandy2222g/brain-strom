# Markdown Strip Links

Strip inline Markdown links (`[text](url)` -> `text`) and optionally images (`![alt](url)` -> `alt`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn mdstriplinks.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /strip` — body `{"markdown_text": "...", "keep_images": false}` -> `{"output", "links_removed", "images_removed"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

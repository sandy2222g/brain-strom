# Markdown Image Audit

Audit inline Markdown images (`![alt](url)`) while ignoring fenced code blocks. Flags missing alt text and empty URLs, and classifies external vs relative image links.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn mdimgaudit.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /audit` — body `{"markdown_text": "..."}` -> image audit summary and list

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# Markdown Table Align

Neatly align GitHub Flavored Markdown (GFM) pipe tables, preserving left (`:---`), center (`:---:`), and right (`---:`) alignment markers.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn mdtblalign.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /align` — body `{"markdown_text": "..."}` -> `{"markdown", "rows", "cols"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

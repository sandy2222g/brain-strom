# Text Quote Converter

Convert between straight ASCII quotes (`"`, `'`) and smart/curly typographic quotes (`“”`, `‘’`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn quoteconv.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /convert` — body `{"text": "...", "style": "straight"|"curly"}` -> `{"output", "style", "changed_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

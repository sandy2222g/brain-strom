# JSON String Unescape

Unescape JSON-escaped strings (with or without surrounding double quotes), decoding `\n`, `\t`, `\"`, `\\`, and `\uXXXX` sequences while rejecting invalid escapes.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn jstrunesc.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /unescape` — body `{"raw": "..."}` -> `{"output", "input_chars", "output_chars", "line_count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

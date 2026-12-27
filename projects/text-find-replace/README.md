# Text Find & Replace

Find and replace substrings in text with optional case-insensitive (`ignore_case`) and whole-word (`whole_word`) matching.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn findrep.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /replace` — body `{"text": "...", "find": "...", "replace": "", "ignore_case": false, "whole_word": false}` -> `{"output", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

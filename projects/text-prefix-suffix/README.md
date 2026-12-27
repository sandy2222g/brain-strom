# Text Prefix & Suffix Tool

Apply a prefix and/or suffix to each line of multiline text, with options to skip blank lines and trim whitespace first.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn presuf.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /wrap` — body `{"text": "...", "prefix": "", "suffix": "", "skip_blank": true, "trim": false}` -> `{"output", "modified_lines", "total_lines"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

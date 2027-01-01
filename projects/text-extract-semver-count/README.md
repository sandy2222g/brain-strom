# Text Extract SemVer Count

Extract semantic version strings (`v?MAJOR.MINOR.PATCH(-pre)?(+build)?`) from text and count occurrences sorted by frequency descending then version ascending.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn semvcnt.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /count` — body `{"text": "..."}` -> `{"items": [{"version", "count"}], "total", "unique"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# Text Extract SemVer

Extract semantic version strings (`v?MAJOR.MINOR.PATCH(-pre)?(+build)?`) from plain text or release notes.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extsemver.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "...", "unique": true}` -> `{"versions", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

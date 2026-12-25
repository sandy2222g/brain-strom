# HTTP-Date Converter

Convert between RFC 7231 / IMF-fixdate HTTP-date strings, ISO-8601 UTC timestamps, and Unix epoch seconds.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn httpdate.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /to-http` — body `{"value": "<iso-8601 or epoch>"}` -> `{"http_date", "iso_utc", "epoch_s"}`
- `POST /from-http` — body `{"value": "<http-date>"}` -> `{"http_date", "iso_utc", "epoch_s"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

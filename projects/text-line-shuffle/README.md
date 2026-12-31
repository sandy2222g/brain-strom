# Text Line Shuffle

Shuffle lines of multiline text with an optional deterministic `seed` and an option to drop blank lines.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn lineshuf.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /shuffle` — body `{"text": "...", "seed": null, "drop_blank": true}` -> `{"output", "line_count", "seed"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

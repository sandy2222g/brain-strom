# Text Extract Numbers

Extract signed integers and floating-point numbers from plain text and compute `count`, `sum`, `min`, and `max`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn extnum.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /extract` — body `{"text": "..."}` -> `{"numbers", "count", "sum", "min", "max"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

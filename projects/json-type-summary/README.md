# JSON Type Summary

Parse a JSON document and report its root type, maximum nesting depth, total node count, and counts per JSON type (`object`, `array`, `string`, `integer`, `float`, `boolean`, `null`).

## Run the API & UI

```bash
PYTHONPATH=src uvicorn jtypesum.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /summarize` — body `{"raw_json": "..."}` -> `{"root_type", "max_depth", "total_nodes", "counts"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# HTTP Range Parser

Parse and validate HTTP `Range: bytes=...` headers (`start-end`, `start-`, `-suffix`, and multi-range) against a resource size and generate `Content-Range` output.

## Run

```bash
PYTHONPATH=src uvicorn httprange.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

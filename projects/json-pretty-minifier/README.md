# JSON Pretty & Minifier

Pretty-print or minify JSON payloads with optional key sorting, validation, and byte-size comparison.

## Run

```bash
PYTHONPATH=src uvicorn jsonfmt.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

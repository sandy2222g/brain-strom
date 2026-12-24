# Line Ending Normalizer

Detect and normalize `LF`, `CRLF`, and `CR` line endings, optionally trimming trailing spaces/tabs and ensuring a final newline.

## Run

```bash
PYTHONPATH=src uvicorn eolnorm.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

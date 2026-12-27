# String Escape Studio

Escape and unescape strings for `json`, `html`, and `url` contexts using Python stdlib helpers.

## Run

```bash
PYTHONPATH=src uvicorn strescape.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

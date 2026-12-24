# String Diff Inline

Compare two multiline text inputs using Python's `difflib`, returning similarity ratio, added/removed line counts, and unified diff output.

## Run

```bash
PYTHONPATH=src uvicorn strdiff.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

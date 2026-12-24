# JSON Path Picker

Extract values from nested JSON using dot notation (`user.name`), bracket array indices (`items[0]`, `items[-1]`), and optional leading `$.`.

## Run

```bash
PYTHONPATH=src uvicorn jpathpick.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

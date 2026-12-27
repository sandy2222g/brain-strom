# Slug & URL Builder

Generate clean ASCII URL slugs and UTM-tagged campaign links.

## Run

```bash
PYTHONPATH=src uvicorn slugurl.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

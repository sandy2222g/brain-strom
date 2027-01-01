# Text Extract Word Diff

Compare two strings word-by-word using `difflib.SequenceMatcher`, reporting `similarity`, `added`, `removed`, and `equal`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn worddiff.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /diff` — body `{"left": "...", "right": "..."}` -> `{"similarity", "added", "removed", "equal"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

# Text Frequency Counter

Count top word frequencies (with percentage shares) and top bigrams from any text, with optional English stopword filtering.

## Run

```bash
PYTHONPATH=src uvicorn txtfreq.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

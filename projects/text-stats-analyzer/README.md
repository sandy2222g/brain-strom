# Text Stats Analyzer

Analyze text for character, word, sentence, paragraph, and line counts, estimated reading time, and top word frequency.

## Run

```bash
PYTHONPATH=src uvicorn textstats.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

# Duration Parser Studio

Parse compound duration strings (`2h 30m 15s`, `1.5h`, `500ms`) into seconds, milliseconds, human-readable text, ISO-8601, and clock format.

## Run

```bash
PYTHONPATH=src uvicorn durstudio.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

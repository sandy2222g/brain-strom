# Unix Timestamp Studio

Convert between Unix epoch timestamps (seconds or milliseconds with auto-detection) and ISO-8601 / RFC 2822 UTC timestamps.

## Run

```bash
PYTHONPATH=src uvicorn epochstudio.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

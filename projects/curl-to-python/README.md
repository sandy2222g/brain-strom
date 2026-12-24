# curl to Python

Convert `curl` commands into clean Python `httpx` or `requests` code snippets supporting `-X`/`--request`, `-H`/`--header`, `-d`/`--data`/`--data-raw`, and `-u`/`--user`.

## Run

```bash
PYTHONPATH=src uvicorn curl2py.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

# Dotenv Template Generator

Convert a `.env` file into a shareable `.env.example` template while preserving comments, blank lines, and `export ` prefixes.

## Run

```bash
PYTHONPATH=src uvicorn envtmpl.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

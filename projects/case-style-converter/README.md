# Case Style Converter

Convert identifiers and phrases across `snake_case`, `camelCase`, `PascalCase`, `kebab-case`, `CONSTANT_CASE`, and `Title Case`.

## Run

```bash
PYTHONPATH=src uvicorn casestyle.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

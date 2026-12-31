# Text Identifier Case Converter

Convert whitespace-separated identifiers between `snake_case`, `camelCase`, `kebab-case`, and `PascalCase`, including acronyms such as `HTTPServerError`.

## Run the API & UI

```bash
PYTHONPATH=src uvicorn camelsnake.api:app --reload
```

Open `http://127.0.0.1:8000` in your browser.

## Endpoints

- `GET /health` — health check
- `GET /` — standalone web UI
- `POST /convert` — body `{"text": "...", "target": "snake"|"camel"|"kebab"|"pascal"}` -> `{"output", "target", "count"}`

## Test & Lint

```bash
PYTHONPATH=src pytest -q tests
ruff check .
```

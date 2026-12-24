# Markdown Badge Maker

Generate crisp, self-contained SVG status badges with named or hex colors and safe XML escaping.

## Run

```bash
PYTHONPATH=src uvicorn mdbadge.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

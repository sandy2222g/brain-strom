# Gitignore Builder

Compose deduplicated `.gitignore` files from built-in templates (`python`, `node`, `go`, `rust`, `macos`, `windows`, `vscode`, `jetbrains`) plus optional custom rules.

## Run

```bash
PYTHONPATH=src uvicorn gibuild.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

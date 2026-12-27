# SemVer Sort Tool

Sort semantic versions according to SemVer precedence rules (including prerelease ordering and optional `v` prefixes), while reporting invalid entries.

## Run

```bash
PYTHONPATH=src uvicorn semversort.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

# SemVer Bump Tool

Parse and bump semantic versions across `major`, `minor`, `patch`, `prerelease`, and `release` modes.

## Run

```bash
PYTHONPATH=src uvicorn semverbumper.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

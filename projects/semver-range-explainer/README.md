# SemVer Range Explainer

Translate SemVer range specifiers (`^1.2.3`, `~1.2.3`, `1.2.*`, `*`, and comparator clauses like `>=1.0.0 <2.0.0`) into plain-English explanations and bounds.

## Run

```bash
PYTHONPATH=src uvicorn semverexp.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

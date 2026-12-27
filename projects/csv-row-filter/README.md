# CSV Row Filter

Filter CSV rows using column predicates (`equals`, `contains`, `startswith`, `gt`, `lt`).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn csvfilter.api:app --reload
```

# HTTP Connection Header Parser

Parse HTTP `Connection` headers into deduplicated tokens and flag `keep-alive`, `close`, and `upgrade`.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn connhdr.api:app --reload
```

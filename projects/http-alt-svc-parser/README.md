# HTTP Alt-Svc Header Parser

Parse RFC 7838 HTTP `Alt-Svc` headers (`clear` or protocol/authority/max-age service listings).

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn altsvc.api:app --reload
```

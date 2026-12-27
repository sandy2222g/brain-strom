# Text Indent Tool

Indent, dedent, or convert leading tabs and spaces in multi-line text.

## Run Tests

```bash
PYTHONPATH=src pytest -q
ruff check .
```

## Run Server

```bash
PYTHONPATH=src uvicorn txtindent.api:app --reload
```

# XML Pretty Formatter

Validate and pretty-print XML documents using Python's `xml.etree.ElementTree`.

## Run

```bash
PYTHONPATH=src uvicorn xmlfmt.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

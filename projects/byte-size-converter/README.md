# Byte Size Converter

Convert byte sizes across `B`, SI decimal units (`KB`, `MB`, `GB`, `TB`), and IEC binary units (`KiB`, `MiB`, `GiB`, `TiB`).

## Run

```bash
PYTHONPATH=src uvicorn bytesize.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

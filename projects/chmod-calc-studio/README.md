# Chmod Calc Studio

Convert Unix file permissions between octal (`755`, `0644`) and symbolic (`rwxr-xr-x`, `-rw-r--r--`) notation.

## Run

```bash
PYTHONPATH=src uvicorn chmodcalc.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

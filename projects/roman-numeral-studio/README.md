# Roman Numeral Studio

Convert integers (`1`–`3999`) to and from canonical Roman numerals with strict validation.

## Run

```bash
PYTHONPATH=src uvicorn romanstudio.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

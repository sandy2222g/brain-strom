# Color Contrast Checker

Compute WCAG 2.1 relative luminance and contrast ratios for hex color pairs with AA/AAA compliance badges.

## Run

```bash
PYTHONPATH=src uvicorn contrastchk.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

# Color Palette Tints

Generate tints (blended toward white), shades (blended toward black), and the complementary hex color for any `#rgb` or `#rrggbb` input.

## Run

```bash
PYTHONPATH=src uvicorn colortints.api:app --reload
```

Open http://127.0.0.1:8000 in a browser.

## Test & Lint

```bash
PYTHONPATH=src pytest -q
ruff check .
```

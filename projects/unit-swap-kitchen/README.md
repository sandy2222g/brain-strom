# unit-swap-kitchen

Scale a recipe to a new number of servings and convert amounts between metric and US units.

## What it does

- `scale(amount, from_servings, to_servings)` multiplies an ingredient amount by `to_servings / from_servings`.
- `convert(amount, from_unit, to_unit)` converts between mass units (g, kg, oz, lb) or volume units (ml, l, cup, tbsp, tsp). Mixing mass and volume raises `ValueError`.
- `format_amount(x)` prints a number with up to 2 decimals and no trailing zeros.
- `static/index.html` is a single-file browser page that does the same work with inline CSS and JS. It follows light/dark mode from the system setting.

Supported units: `g`, `kg`, `ml`, `l`, `cup` (240 ml), `tbsp` (15 ml), `tsp` (5 ml), `oz` (28.3495 g), `lb` (453.592 g).

## Run the tests

```
cd projects/unit-swap-kitchen
PYTHONPATH=src python -m pytest -q
```

## Open the web page

Open `static/index.html` in a browser. No server or network access is needed.

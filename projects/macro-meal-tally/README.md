# Macro Tally

Type in what you ate, in grams, and see today's calories, protein, carbs and fat against your targets, with a split of energy by macro. No account, no app store, nothing sent anywhere.

![demo](docs/demo.png)

## Problem
Tracking apps ask for an account, a subscription and a lot of taps. Someone who only wants today's total for a few meals gets nothing from them.

## Solution
A bundled table of about 65 common foods (values per 100 g). Add a food in grams to breakfast, lunch, dinner or snacks. The day view sums each meal and the whole day, shows how far you are from each target, and splits the energy into protein, carbs and fat (4, 4 and 9 kcal per gram). Targets can be changed in the page.

## Architecture
```mermaid
flowchart LR
  UI[static/index.html rings, meals, search] -->|GET /api/foods| API[FastAPI api.py]
  UI -->|POST /api/day/items, DELETE| API
  UI -->|GET /api/day, PUT /api/targets| API
  API --> CORE[core.py: scale, sum, progress, energy split]
  CORE --> DATA[data/foods.json]
  CORE --> LOG[in-memory DayLog]
```

## Setup
```bash
pip install -r requirements-dev.txt
PYTHONPATH=src uvicorn macrotally.api:app --reload   # http://localhost:8000
pytest -q && ruff check .
```
Endpoints: `GET /health`, `GET /api/foods?q=`, `POST /api/day/items`, `DELETE /api/day/items/{id}`, `GET /api/day`, `PUT /api/targets`.

## Design decisions
- Per-100 g table, scaled by grams: one number per food, and the arithmetic is easy to check by hand (see the tests).
- Energy split uses the standard 4, 4 and 9 kcal per gram for protein, carbs and fat.
- Day log in memory: no accounts, no personal data stored. A restart clears the day.
- Meals are fixed (breakfast, lunch, dinner, snacks) so the day view is always complete.

## Limitations
- The food values are approximate, rounded, and for a rough check only. Read the label for anything that matters.
- One person, one day, no history, no micronutrients, no portion weights other than grams.
- Not dietary advice.

## Data
`data/foods.json`: approximate nutrition values for common foods, written for this demo. MIT with the repo.

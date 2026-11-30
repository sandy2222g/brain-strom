# Medication Dose Timer

![demo](docs/demo.png)

## Problem
Someone on a multi-dose regimen cannot tell, from memory, whether enough time has passed since the last dose or whether the day's limit is already reached.

## Solution
Each medicine has a minimum interval between doses and a maximum number of doses in any rolling 24 hours. The page shows the earliest time the next dose is safe, a countdown, the doses used in the last 24 h, and a timeline. Logging a dose too early or past the limit shows a warning but still records the dose, so the log matches what really happened.

The example medicines are invented. Nothing here is medical advice: follow the label or your prescriber.

## Architecture
```
static/index.html --GET /api/medicines, GET /api/medicines/{id}/status, POST /api/medicines/{id}/doses--> api.py (FastAPI)
                                                                                                          --> core.py (interval, rolling window, in-memory store)
```

## Setup
```
pip install -r requirements-dev.txt
PYTHONPATH=src uvicorn medtimer.api:app --host 127.0.0.1 --port 8000
PYTHONPATH=src pytest -q && ruff check .
```

Endpoints: `GET /health`, `GET /api/medicines`, `POST /api/medicines` (name, min_interval_h, max_per_24h), `POST /api/medicines/{id}/doses` (optional ISO timestamp with offset), `GET /api/medicines/{id}/status?now=`.

Data is held in memory and resets on restart.

## Design decisions
- Rolling 24 h window for the cap, not calendar days, because a dose at 23:00 still counts at 01:00.
- The next safe time is computed exactly from the dose history: the earliest moment that satisfies both rules.
- Warn, do not block: a person who already took a dose should not be stopped from recording it.
- The current time is an input to status, so results can be tested without the clock.

## Limitations
- One person, in memory only; no accounts or persistence.
- No pharmacokinetics; the rules are the ones you enter.

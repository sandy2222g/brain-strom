# Shift Overlap Finder

## Problem
When do teammates in different time zones overlap on working hours?

## Solution
Converts local working windows into UTC hours and reports all overlapping hours and the best slot.

## Architecture
FastAPI backend (`src/shiftoverlap/api.py`), core (`src/shiftoverlap/core.py`), UI (`static/index.html`).

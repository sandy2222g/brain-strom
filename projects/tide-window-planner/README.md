# Tide Window Planner

## Problem
When is the water high enough to launch a boat given a simple tide table?

## Solution
Interpolates between tide points with cosine interpolation and returns safe launch windows.

## Architecture
FastAPI backend (`src/tidewin/api.py`), core (`src/tidewin/core.py`), UI (`static/index.html`).

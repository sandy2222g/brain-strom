# Aspect Ratio Scaler

## Problem
What height gives me the exact same aspect ratio at my target width?

## Solution
Computes simplified GCD aspect ratio and scales width/height cleanly.

## Architecture
FastAPI backend (`src/aspectscale/api.py`), core (`src/aspectscale/core.py`), UI (`static/index.html`).

# Stock Sizes Cutlist

## Problem
Which stock boards do I buy to cut this list with least waste?

## Solution
First-fit-decreasing 1D bin packing with saw kerf allowance.

## Architecture
FastAPI backend (`src/cutlist/api.py`), core (`src/cutlist/core.py`), UI (`static/index.html`).

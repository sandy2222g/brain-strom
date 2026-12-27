# Passage Reading Level

## Problem
What reading grade is this text and which sentences are hardest?

## Solution
Pure-stdlib syllable heuristic calculating Flesch Reading Ease, FK Grade, and per-sentence scores.

## Architecture
FastAPI backend (`src/readlevel/api.py`), core (`src/readlevel/core.py`), UI (`static/index.html`).

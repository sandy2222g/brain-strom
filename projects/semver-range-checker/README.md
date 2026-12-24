# SemVer Range Checker

## Problem
Does this semantic version satisfy a comparator constraint?

## Solution
Parses `major.minor.patch` and evaluates space-separated comparators (`>=`, `<=`, `>`, `<`, `==`).

## Architecture
FastAPI backend (`src/semverchk/api.py`), core (`src/semverchk/core.py`), UI (`static/index.html`).

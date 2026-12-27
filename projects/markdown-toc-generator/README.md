# Markdown TOC Generator

## Problem
How do I quickly generate a slugified Table of Contents from a Markdown document?

## Solution
Parses ATX headings (`#`..`######`) and emits nested Markdown links with unique slugs.

## Architecture
FastAPI backend (`src/mdtoc/api.py`), core (`src/mdtoc/core.py`), UI (`static/index.html`).

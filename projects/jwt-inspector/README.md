# JWT Inspector

## Problem
What claims are inside this JWT token and is it expired?

## Solution
Decodes base64url header and payload segments locally without transmitting secrets.

## Architecture
FastAPI backend (`src/jwtinspect/api.py`), core (`src/jwtinspect/core.py`), UI (`static/index.html`).

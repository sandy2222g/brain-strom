"""FastAPI app."""

from __future__ import annotations

from datetime import datetime
from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from . import core

app = FastAPI(title="Cron Explainer")
STATIC = Path(__file__).resolve().parents[2] / "static" / "index.html"
DEFAULT_START = "2026-11-17T12:00:00"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=1)
def _examples_cache() -> dict[str, object]:
    return {"examples": core.examples(), "start": DEFAULT_START}


@app.get("/examples")
def examples() -> dict[str, object]:
    try:
        return _examples_cache()
    except core.CronError as err:
        raise HTTPException(500, str(err)) from err


@app.get("/explain")
def explain(
    expr: str = Query(..., max_length=120),
    start: str = Query(DEFAULT_START, max_length=40),
    n: int = Query(5, ge=1, le=20),
) -> dict[str, object]:
    try:
        after = datetime.fromisoformat(start)
        runs = core.next_runs(expr, after, n)
        return {"expr": expr, "meaning": core.explain(expr), "start": start,
                "runs": [r.strftime("%Y-%m-%d %H:%M %a") for r in runs]}
    except (core.CronError, ValueError) as e:
        raise HTTPException(422, str(e)) from e


@app.get("/")
def index() -> FileResponse:
    if not STATIC.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(STATIC)

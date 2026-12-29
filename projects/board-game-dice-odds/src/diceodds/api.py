"""FastAPI app."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from . import core

app = FastAPI(title="Board Game Dice Odds")
STATIC = Path(__file__).resolve().parents[2] / "static" / "index.html"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=1)
def _cached_presets() -> list[dict[str, object]]:
    return core.presets()


@app.get("/presets")
def presets() -> dict[str, object]:
    try:
        return {"presets": _cached_presets()}
    except core.DiceError as e:
        raise HTTPException(500, str(e)) from e


@app.get("/odds")
def odds(
    expr: str = Query(..., max_length=60),
    target: int | None = Query(None, ge=-10_000, le=10_000),
) -> dict[str, object]:
    try:
        return core.analyse(expr, target)
    except core.DiceError as e:
        raise HTTPException(422, str(e)) from e


@app.get("/")
def index() -> FileResponse:
    if not STATIC.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(STATIC)

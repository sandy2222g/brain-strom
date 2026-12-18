"""FastAPI app."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from . import core

app = FastAPI(title="Elo Rating League")
STATIC = Path(__file__).resolve().parents[2] / "static" / "index.html"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=1)
def _leaderboard_cache() -> dict[str, object]:
    return {"players": core.leaderboard()}


@lru_cache(maxsize=1)
def _evaluation_cache() -> dict[str, object]:
    return core.evaluate()


@app.get("/leaderboard")
def leaderboard() -> dict[str, object]:
    return _leaderboard_cache()


@app.get("/evaluation")
def evaluation() -> dict[str, object]:
    return _evaluation_cache()


@app.get("/predict")
def predict(a: str, b: str) -> dict[str, object]:
    try:
        return core.predict(a, b)
    except core.LeagueError as e:
        raise HTTPException(422, str(e)) from e


@app.get("/")
def index() -> FileResponse:
    if not STATIC.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(STATIC)

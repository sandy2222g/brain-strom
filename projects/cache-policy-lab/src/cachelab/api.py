"""FastAPI app for the cache policy lab."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .core import CacheError, curve

app = FastAPI(title="Cache Policy Lab")
STATIC = Path(__file__).resolve().parents[2] / "static"
SIZES = [2, 5, 10, 20, 40, 80, 160]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=32)
def _cached_curve(kind: str, seed: int) -> dict[str, list[float]]:
    return curve(kind, SIZES, seed=seed)


@app.get("/curve")
def hit_curve(kind: str = "zipf", seed: int = Query(0, ge=0, le=10**6)) -> dict[str, object]:
    try:
        return {"sizes": SIZES, "curves": _cached_curve(kind, seed)}
    except CacheError as e:
        raise HTTPException(422, str(e)) from e


@app.get("/")
def index() -> FileResponse:
    html = STATIC / "index.html"
    if not html.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(html)


app.mount("/static", StaticFiles(directory=STATIC), name="static")

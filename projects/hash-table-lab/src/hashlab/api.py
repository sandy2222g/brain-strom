"""FastAPI app for the hash table lab."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .core import HashError, curves

app = FastAPI(title="Hash Table Lab")
STATIC = Path(__file__).resolve().parents[2] / "static"
LOADS = [0.1, 0.3, 0.5, 0.7, 0.8, 0.9]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=1)
def _cached_curves() -> dict[str, object]:
    return {"loads": LOADS, "curves": curves(LOADS)}


@app.get("/curves")
def get_curves() -> dict[str, object]:
    try:
        return _cached_curves()
    except HashError as err:
        raise HTTPException(status_code=500, detail=str(err)) from err


@app.get("/")
def index() -> FileResponse:
    path = STATIC / "index.html"
    if not path.is_file():
        raise HTTPException(status_code=404, detail="UI not found")
    return FileResponse(path)


app.mount("/static", StaticFiles(directory=STATIC), name="static")

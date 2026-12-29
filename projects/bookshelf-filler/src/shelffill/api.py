"""FastAPI app for the bookshelf filler."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from shelffill.core import ShelfError, compare, load

ROOT = Path(__file__).resolve().parents[2]


class BookIn(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    thickness: float = Field(gt=0, allow_inf_nan=False)
    height: float = Field(gt=0, allow_inf_nan=False)


class In(BaseModel):
    shelf_width: float = Field(gt=0, allow_inf_nan=False)
    books: list[BookIn] = Field(min_length=1, max_length=500)


app = FastAPI(title="Bookshelf Filler", version="1.0.0")


@lru_cache(maxsize=1)
def _cached_load() -> dict[str, Any]:
    return load()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/sample")
def sample() -> dict[str, Any]:
    try:
        return _cached_load()
    except ShelfError as err:
        raise HTTPException(500, str(err)) from err


@app.post("/fill")
def run(body: In) -> dict[str, Any]:
    try:
        return compare([b.model_dump() for b in body.books], body.shelf_width)
    except (ShelfError, KeyError, TypeError, ValueError) as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    html = ROOT / "static" / "index.html"
    if not html.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(html)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

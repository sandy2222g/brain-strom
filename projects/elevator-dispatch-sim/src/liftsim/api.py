"""FastAPI app."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from . import core

app = FastAPI(title="Elevator Dispatch Simulator")
STATIC = Path(__file__).resolve().parents[2] / "static" / "index.html"


class Trip(BaseModel):
    time_s: int = Field(ge=0, le=86400)
    origin: int
    dest: int


class Scenario(BaseModel):
    trips: list[Trip] | None = Field(default=None, max_length=2000)
    floors: int = Field(default=12, ge=2, le=40)
    capacity: int = Field(default=8, ge=1, le=20)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=1)
def _sample_cache() -> dict[str, object]:
    return {"trips": [{"time_s": p.t, "origin": p.origin, "dest": p.dest} for p in core.load()]}


@app.get("/sample")
def sample() -> dict[str, object]:
    try:
        return _sample_cache()
    except core.LiftError as err:
        raise HTTPException(500, str(err)) from err


@app.post("/compare")
def compare(s: Scenario) -> dict[str, object]:
    try:
        people = [core.Person(t.time_s, t.origin, t.dest) for t in s.trips] if s.trips else None
        return {"results": core.compare(people, s.floors, s.capacity)}
    except core.LiftError as e:
        raise HTTPException(422, str(e)) from e


@app.get("/")
def index() -> FileResponse:
    if not STATIC.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(STATIC)

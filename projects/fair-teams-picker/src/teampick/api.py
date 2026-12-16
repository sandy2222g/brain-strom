"""FastAPI app for the fair teams picker."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, StrictInt

from teampick.core import TeamError, broken_rules, load, split, top_two_picks

ROOT = Path(__file__).resolve().parents[2]


class PlayerIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    skill: StrictInt = Field(ge=1, le=10)


class SplitIn(BaseModel):
    players: list[PlayerIn] = Field(max_length=40)
    keep_apart: list[tuple[str, str]] = []
    keep_together: list[tuple[str, str]] = []


app = FastAPI(title="Fair Teams Picker", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/sample")
def sample() -> dict[str, Any]:
    try:
        return load()
    except (TeamError, OSError) as err:
        raise HTTPException(500, str(err)) from err


@app.post("/split")
def make_split(body: SplitIn) -> dict[str, Any]:
    try:
        players = [p.model_dump() for p in body.players]
        apart = [list(p) for p in body.keep_apart]
        together = [list(p) for p in body.keep_together]
        best = split(players, apart, together)
        naive = top_two_picks(players)
    except (TeamError, KeyError, ValueError, TypeError) as err:
        raise HTTPException(422, str(err)) from err
    return {
        "best": best,
        "captains_pick": naive,
        "captains_broken_rules": broken_rules(naive, apart, together),
    }


@app.get("/")
def index() -> FileResponse:
    index_path = ROOT / "static" / "index.html"
    if not index_path.is_file():
        raise HTTPException(404, detail="UI not found")
    return FileResponse(index_path)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

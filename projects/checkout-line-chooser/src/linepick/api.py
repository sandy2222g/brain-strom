"""FastAPI app for the checkout line chooser."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from linepick.core import LineError, build, fewest_people, load, rank

ROOT = Path(__file__).resolve().parents[2]


class LaneIn(BaseModel):
    name: str = Field(min_length=1, max_length=60)
    seconds_per_item: float = Field(gt=0, allow_inf_nan=False)
    overhead: float = Field(ge=0, allow_inf_nan=False)
    ahead: list[int] = Field(max_length=200)
    item_limit: int | None = Field(default=None, ge=1)


class PickIn(BaseModel):
    lanes: list[LaneIn] = Field(min_length=1, max_length=50)
    items: int = Field(ge=1, le=500)


app = FastAPI(title="Checkout Line Chooser", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@lru_cache(maxsize=1)
def _sample_cache() -> dict[str, Any]:
    return load()


@app.get("/sample")
def sample() -> dict[str, Any]:
    try:
        return _sample_cache()
    except LineError as err:
        raise HTTPException(500, str(err)) from err


@app.post("/pick")
def pick(body: PickIn) -> dict[str, Any]:
    try:
        lanes = build([lane.model_dump() for lane in body.lanes])
        rows = rank(lanes, body.items)
        naive = fewest_people(lanes, body.items)
    except (LineError, KeyError, ValueError, TypeError) as err:
        raise HTTPException(422, str(err)) from err
    secs = {r["name"]: r["seconds"] for r in rows}
    best = rows[0]
    return {
        "rows": rows,
        "best": best["name"],
        "fewest_people": naive,
        "extra_seconds_if_fewest_people": round(secs[naive] - best["seconds"], 2),
    }


@app.get("/")
def index() -> FileResponse:
    index_path = ROOT / "static" / "index.html"
    if not index_path.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(index_path)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

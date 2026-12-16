"""FastAPI app for the final grade calculator."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, StrictInt

from gradeneed.core import GradeError, analyse, load, naive_mean

ROOT = Path(__file__).resolve().parents[2]


class CategoryIn(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    weight: float = Field(gt=0, le=100, allow_inf_nan=False)
    drop_lowest: StrictInt = Field(ge=0, le=100)
    scores: list[float] = Field(max_length=200)


class In(BaseModel):
    bands: dict[str, float]
    categories: list[CategoryIn] = Field(max_length=30)


app = FastAPI(title="Final Grade Needed", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/sample")
def sample() -> dict[str, Any]:
    try:
        return load()
    except (GradeError, OSError) as err:
        raise HTTPException(500, str(err)) from err


@app.post("/analyse")
def run(body: In) -> dict[str, Any]:
    try:
        if any(not math.isfinite(v) for v in body.bands.values()):
            raise GradeError("band cutoffs must be finite")
        cats = [c.model_dump() for c in body.categories]
        out = analyse(cats, body.bands)
        out["naive_mean"] = naive_mean(cats)
        return out
    except (GradeError, KeyError, TypeError, ValueError) as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    index_path = ROOT / "static" / "index.html"
    if not index_path.is_file():
        raise HTTPException(404, detail="UI not found")
    return FileResponse(index_path)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

"""FastAPI app for the cafe demand forecaster."""

from __future__ import annotations

from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from cafecast.core import ForecastError, evaluate, load, plan_bakes

ROOT = Path(__file__).resolve().parents[2]


class In(BaseModel):
    last_day: date
    sold: list[float] = Field(min_length=21, max_length=730)
    days: int = Field(default=7, ge=1, le=28)


app = FastAPI(title="Cafe Demand Forecaster", version="1.0.0")


@lru_cache(maxsize=1)
def _cached_evaluation() -> dict[str, Any]:
    return evaluate()


@lru_cache(maxsize=1)
def _cached_load() -> tuple[list[date], list[float]]:
    return load()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/evaluation")
def evaluation() -> dict[str, Any]:
    return _cached_evaluation()


@app.get("/sample")
def sample() -> dict[str, Any]:
    dates, y = _cached_load()
    return {"last_day": dates[-1].isoformat(), "sold": y}


@app.post("/plan")
def run(body: In) -> dict[str, Any]:
    try:
        return plan_bakes(body.sold, body.last_day, body.days)
    except ForecastError as err:
        raise HTTPException(422, str(err)) from err


@app.get("/")
def index() -> FileResponse:
    html = ROOT / "static" / "index.html"
    if not html.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(html)


app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

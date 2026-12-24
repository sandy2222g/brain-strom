"""FastAPI app for Verlet Cloth Physics."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from verlet_cloth_physics.core import init_cloth, step_cloth

ROOT = Path(__file__).resolve().parents[2]
PRESETS = ["curtain", "flag", "bridge"]


class InitIn(BaseModel):
    preset: str = "curtain"
    rows: int = Field(default=8, ge=3, le=16)
    cols: int = Field(default=12, ge=3, le=20)


class StepIn(BaseModel):
    state: dict[str, Any]
    dt: float = Field(default=0.016, gt=0.001, le=0.05, allow_inf_nan=False)
    gravity: float = Field(default=420.0, ge=0, le=2000, allow_inf_nan=False)
    wind: float = Field(default=60.0, ge=-500, le=500, allow_inf_nan=False)
    iterations: int = Field(default=4, ge=1, le=12)
    tear_ratio: float = Field(default=2.2, ge=1.2, le=10.0, allow_inf_nan=False)
    steps: int = Field(default=1, ge=1, le=20)


app = FastAPI(title="Verlet Cloth Physics", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/presets")
def presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/init")
def init(body: InitIn) -> dict[str, Any]:
    return init_cloth(body.preset, body.rows, body.cols)


@app.post("/step")
def step(body: StepIn) -> dict[str, Any]:
    return step_cloth(body.state, body.dt, body.gravity, body.wind, body.iterations, body.tear_ratio, body.steps)


@app.get("/")
def index() -> FileResponse:
    p = ROOT / "static" / "index.html"
    if not p.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(p)

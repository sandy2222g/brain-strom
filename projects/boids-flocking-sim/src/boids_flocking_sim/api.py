"""FastAPI application for Boids Flocking Simulator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, init_flock, step_flock

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Boids Flocking Simulator", version="1.0.0")


class InitRequest(BaseModel):
    preset: str = "tight_flock"
    count: int = 40
    seed: int = 42


class StepRequest(BaseModel):
    state: dict[str, Any]
    params: dict[str, float] = {}
    steps: int = 1


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/init")
def init_endpoint(req: InitRequest) -> dict[str, Any]:
    return {"state": init_flock(preset=req.preset, count=req.count, seed=req.seed)}


@app.post("/api/step")
def step_endpoint(req: StepRequest) -> dict[str, Any]:
    return step_flock(req.state, params=req.params, steps=req.steps)

"""FastAPI application for Fluid Navier-Stokes 2D."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import PRESETS, init_fluid, step_fluid

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Fluid Navier-Stokes 2D", version="1.0.0")


class InitRequest(BaseModel):
    preset: str = "twin_jets"
    size: int = 24


class StepRequest(BaseModel):
    state: dict[str, Any]
    dt: float = Field(default=0.05, gt=0, allow_inf_nan=False)
    viscosity: float = Field(default=0.001, ge=0, allow_inf_nan=False)
    diffusion: float = Field(default=0.001, ge=0, allow_inf_nan=False)
    steps: int = 1
    impulse: dict[str, float] | None = None


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/init")
def init_endpoint(req: InitRequest) -> dict[str, Any]:
    state = init_fluid(preset=req.preset, size=req.size)
    return {"state": state}


@app.post("/api/step")
def step_endpoint(req: StepRequest) -> dict[str, Any]:
    return step_fluid(
        state=req.state,
        dt=req.dt,
        viscosity=req.viscosity,
        diffusion=req.diffusion,
        steps=req.steps,
        impulse=req.impulse,
    )

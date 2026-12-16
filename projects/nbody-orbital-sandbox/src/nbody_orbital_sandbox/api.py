"""FastAPI application for N-Body Orbital Sandbox."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, simulate_nbody

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="N-Body Orbital Sandbox", version="1.0.0")


class SimulateRequest(BaseModel):
    bodies: list[dict[str, Any]]
    dt: float = 0.02
    steps: int = 200
    integrator: str = "verlet"
    G: float = 1.0
    softening: float = 0.01


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/simulate")
def simulate_endpoint(req: SimulateRequest) -> dict[str, Any]:
    try:
        return simulate_nbody(
            bodies=req.bodies,
            dt=req.dt,
            steps=req.steps,
            integrator=req.integrator,
            G=req.G,
            softening=req.softening,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

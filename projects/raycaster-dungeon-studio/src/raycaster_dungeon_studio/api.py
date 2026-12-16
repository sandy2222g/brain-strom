"""FastAPI application for Raycaster Dungeon Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, render_frame, step_player

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Raycaster Dungeon Studio", version="1.0.0")


class RenderRequest(BaseModel):
    grid: list[list[int]]
    player: dict[str, float]
    fov_deg: float = 60.0
    width: int = 80


class StepRequest(BaseModel):
    grid: list[list[int]]
    player: dict[str, float]
    action: str
    dt: float = 0.1


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/render")
def render_endpoint(req: RenderRequest) -> dict[str, Any]:
    return render_frame(req.grid, req.player, fov_deg=req.fov_deg, width=req.width)


@app.post("/api/step")
def step_endpoint(req: StepRequest) -> dict[str, Any]:
    updated = step_player(req.grid, req.player, req.action, dt=req.dt)
    return {"player": updated}

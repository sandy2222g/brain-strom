"""FastAPI application for Voronoi Delaunay Lab."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, compute_delaunay_voronoi

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Voronoi Delaunay Lab", version="1.0.0")


class ComputeRequest(BaseModel):
    points: list[dict[str, float]]
    step_index: int | None = None


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/compute")
def compute_endpoint(req: ComputeRequest) -> dict[str, Any]:
    return compute_delaunay_voronoi(req.points, step_index=req.step_index)

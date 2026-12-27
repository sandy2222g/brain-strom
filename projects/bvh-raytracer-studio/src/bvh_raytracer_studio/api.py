"""FastAPI app for BVH Raytracer Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from bvh_raytracer_studio.core import Sphere, Vec3, render_scene

ROOT = Path(__file__).resolve().parents[2]

PRESETS: dict[str, list[dict[str, Any]]] = {
    "cornell-spheres": [
        {"center": [0.0, 0.0, 0.0], "radius": 0.9, "color": [0.95, 0.35, 0.30], "reflect": 0.35},
        {"center": [-1.7, -0.2, -0.6], "radius": 0.7, "color": [0.25, 0.75, 0.95], "reflect": 0.5},
        {"center": [1.7, -0.2, -0.4], "radius": 0.7, "color": [0.35, 0.90, 0.45], "reflect": 0.25},
        {"center": [0.0, -100.9, 0.0], "radius": 100.0, "color": [0.65, 0.68, 0.72], "reflect": 0.1},
    ],
    "sphere-grid": [
        {
            "center": [(i - 1.5) * 1.1, (j - 1.0) * 1.1, -0.8],
            "radius": 0.42,
            "color": [0.2 + 0.2 * i, 0.4 + 0.2 * j, 0.85],
            "reflect": 0.3,
        }
        for i in range(4)
        for j in range(3)
    ],
}


class SphereIn(BaseModel):
    center: tuple[float, float, float]
    radius: float = Field(gt=0, le=500, allow_inf_nan=False)
    color: tuple[float, float, float]
    reflect: float = Field(default=0.25, ge=0, le=1, allow_inf_nan=False)


class RenderIn(BaseModel):
    scene: list[SphereIn] = Field(min_length=1, max_length=64)
    width: int = Field(default=80, ge=16, le=200)
    height: int = Field(default=60, ge=16, le=160)
    max_bounces: int = Field(default=2, ge=0, le=4)
    use_bvh: bool = True


app = FastAPI(title="BVH Raytracer Studio", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/presets")
def presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/render")
def render(body: RenderIn) -> dict[str, Any]:
    spheres = [Sphere(Vec3(*s.center), s.radius, s.color, s.reflect) for s in body.scene]
    return render_scene(spheres, body.width, body.height, body.max_bounces, body.use_bvh)


@app.get("/")
def index() -> FileResponse:
    p = ROOT / "static" / "index.html"
    if not p.is_file():
        raise HTTPException(404, "index.html not found")
    return FileResponse(p)

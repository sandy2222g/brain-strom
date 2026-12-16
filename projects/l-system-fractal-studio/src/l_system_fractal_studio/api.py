"""FastAPI application for L-System Fractal Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, generate_lsystem

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="L-System Fractal Studio", version="1.0.0")


class GenerateRequest(BaseModel):
    axiom: str
    rules: dict[str, str]
    iterations: int = 3
    angle_deg: float = 90.0
    step_len: float = 10.0
    max_segments: int = 10000


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/generate")
def generate_endpoint(req: GenerateRequest) -> dict[str, Any]:
    return generate_lsystem(
        axiom=req.axiom,
        rules=req.rules,
        iterations=req.iterations,
        angle_deg=req.angle_deg,
        step_len=req.step_len,
        max_segments=req.max_segments,
    )

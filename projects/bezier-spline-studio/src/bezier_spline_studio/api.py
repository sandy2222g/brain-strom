"""FastAPI application for Bezier Spline Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import PRESETS, evaluate_spline

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Bezier Spline Studio", version="1.0.0")


class EvaluateRequest(BaseModel):
    points: list[dict[str, float]]
    mode: str = "bezier"
    t: float = Field(default=0.5, allow_inf_nan=False)
    tension: float = Field(default=0.5, allow_inf_nan=False)
    samples: int = 80


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/evaluate")
def evaluate_endpoint(req: EvaluateRequest) -> dict[str, Any]:
    try:
        return evaluate_spline(
            points=req.points,
            mode=req.mode,
            t=req.t,
            tension=req.tension,
            samples=req.samples,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

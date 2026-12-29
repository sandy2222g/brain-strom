"""FastAPI application for Audio DSP Synth Rack."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import PRESETS, PatchCycleError, render_patch

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Audio DSP Synth Rack", version="1.0.0")


class RenderRequest(BaseModel):
    nodes: list[dict[str, Any]]
    edges: list[dict[str, str]]
    sample_rate: int = 8000
    duration: float = Field(default=0.25, gt=0, allow_inf_nan=False)


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/render")
def render_endpoint(req: RenderRequest) -> dict[str, Any]:
    try:
        return render_patch(req.nodes, req.edges, sample_rate=req.sample_rate, duration=req.duration)
    except PatchCycleError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

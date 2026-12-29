"""FastAPI application for FFT Audio Synth."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .core import PRESETS, analyze_signal

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="FFT Audio Synth", version="1.0.0")


class AnalyzeRequest(BaseModel):
    components: list[dict[str, Any]]
    sample_rate: int = 512
    duration: float = Field(default=0.5, gt=0, allow_inf_nan=False)
    window: str = "hann"
    filter: dict[str, Any] = {"type": "none"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/analyze")
def analyze_endpoint(req: AnalyzeRequest) -> dict[str, Any]:
    return analyze_signal(
        components=req.components,
        sample_rate=req.sample_rate,
        duration=req.duration,
        window=req.window,
        filt=req.filter,
    )

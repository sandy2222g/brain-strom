"""FastAPI application for Wave Function Collapse Studio."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, generate_wfc

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Wave Function Collapse Studio", version="1.0.0")


class GenerateRequest(BaseModel):
    preset: str = "circuit_traces"
    width: int = 10
    height: int = 8
    seed: int = 42
    max_steps: int = 200


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/generate")
def generate_endpoint(req: GenerateRequest) -> dict[str, Any]:
    return generate_wfc(
        preset=req.preset,
        width=req.width,
        height=req.height,
        seed=req.seed,
        max_steps=req.max_steps,
    )

"""FastAPI application for CPU Pipeline Simulator."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, simulate_pipeline

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="CPU Pipeline Simulator", version="1.0.0")


class SimulateRequest(BaseModel):
    assembly: str
    forwarding_enabled: bool = True
    max_cycles: int = 80


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/simulate")
def simulate_endpoint(req: SimulateRequest) -> dict[str, Any]:
    try:
        return simulate_pipeline(
            req.assembly,
            forwarding_enabled=req.forwarding_enabled,
            max_cycles=req.max_cycles,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

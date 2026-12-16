"""FastAPI application for Bloom, Cuckoo, and HyperLogLog Lab."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, simulate_structure

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Bloom Cuckoo HLL Lab", version="1.0.0")


class SimulateRequest(BaseModel):
    structure: str
    params: dict[str, Any] = {}
    stream: list[str]


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/simulate")
def simulate_endpoint(req: SimulateRequest) -> dict[str, Any]:
    try:
        return simulate_structure(req.structure, req.params, req.stream)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

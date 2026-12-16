"""FastAPI application for TSP Annealing Lab."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, solve_tsp

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="TSP Annealing Lab", version="1.0.0")


class SolveRequest(BaseModel):
    cities: list[dict[str, float]]
    algorithm: str = "annealing"
    seed: int = 42
    t_start: float = 100.0
    cooling_rate: float = 0.995
    steps: int = 800


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/solve")
def solve_endpoint(req: SolveRequest) -> dict[str, Any]:
    try:
        return solve_tsp(
            cities=req.cities,
            algorithm=req.algorithm,
            seed=req.seed,
            t_start=req.t_start,
            cooling_rate=req.cooling_rate,
            steps=req.steps,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

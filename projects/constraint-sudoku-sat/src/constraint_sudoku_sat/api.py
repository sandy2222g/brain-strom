"""FastAPI application for Constraint Sudoku SAT Solver."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, solve_problem, step_problem

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Constraint Sudoku SAT Solver", version="1.0.0")


class SolveRequest(BaseModel):
    mode: str
    payload: dict[str, Any]
    max_steps: int = 5000


class StepRequest(BaseModel):
    mode: str
    payload: dict[str, Any]
    step_index: int = 0


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/solve")
def solve_endpoint(req: SolveRequest) -> dict[str, Any]:
    try:
        return solve_problem(req.mode, req.payload, max_steps=req.max_steps)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/step")
def step_endpoint(req: StepRequest) -> dict[str, Any]:
    try:
        return step_problem(req.mode, req.payload, step_index=req.step_index)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

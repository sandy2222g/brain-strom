"""FastAPI application for A* / Dijkstra / JPS Pathfinding Lab."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, solve_path

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="A* Dijkstra JPS Lab", version="1.0.0")


class SolveRequest(BaseModel):
    grid: list[list[int]]
    start: list[int]
    goal: list[int]
    algorithm: str = "astar"
    heuristic: str = "octile"
    allow_diagonal: bool = True


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/solve")
def solve_endpoint(req: SolveRequest) -> dict[str, Any]:
    return solve_path(
        grid=req.grid,
        start=req.start,
        goal=req.goal,
        algorithm=req.algorithm,
        heuristic=req.heuristic,
        allow_diagonal=req.allow_diagonal,
    )

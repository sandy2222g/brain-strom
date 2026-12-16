"""FastAPI application for Markov Decision Gridworld."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, run_q_learning, solve_mdp

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Markov Decision Gridworld", version="1.0.0")


class SolveRequest(BaseModel):
    grid: list[list[Any]]
    algorithm: str = "value_iteration"
    gamma: float = 0.9
    noise: float = 0.2
    step_reward: float = -0.04
    max_iters: int = 100


class QLearnRequest(BaseModel):
    grid: list[list[Any]]
    episodes: int = 200
    alpha: float = 0.2
    gamma: float = 0.9
    epsilon: float = 0.15


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/solve")
def solve_endpoint(req: SolveRequest) -> dict[str, Any]:
    try:
        return solve_mdp(
            grid=req.grid,
            algorithm=req.algorithm,
            gamma=req.gamma,
            noise=req.noise,
            step_reward=req.step_reward,
            max_iters=req.max_iters,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/qlearn")
def qlearn_endpoint(req: QLearnRequest) -> dict[str, Any]:
    return run_q_learning(
        grid=req.grid,
        episodes=req.episodes,
        alpha=req.alpha,
        gamma=req.gamma,
        epsilon=req.epsilon,
    )

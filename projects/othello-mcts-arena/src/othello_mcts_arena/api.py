"""FastAPI application for Othello MCTS Arena."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .core import PRESETS, choose_ai_move, count_scores, get_legal_moves

STATIC_DIR = Path(__file__).resolve().parent.parent.parent / "static"

app = FastAPI(title="Othello MCTS Arena", version="1.0.0")


class MovesRequest(BaseModel):
    board: list[list[int]]
    player: int = 1


class AIMoveRequest(BaseModel):
    board: list[list[int]]
    player: int = 1
    engine: str = "alphabeta"
    depth_or_iters: int = 3
    seed: int = 42


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/presets")
def get_presets() -> dict[str, Any]:
    return {"presets": PRESETS}


@app.post("/api/moves")
def moves_endpoint(req: MovesRequest) -> dict[str, Any]:
    return {
        "legal_moves": get_legal_moves(req.board, req.player),
        "scores": count_scores(req.board),
    }


@app.post("/api/ai-move")
def ai_move_endpoint(req: AIMoveRequest) -> dict[str, Any]:
    return choose_ai_move(
        board=req.board,
        player=req.player,
        engine=req.engine,
        depth_or_iters=req.depth_or_iters,
        seed=req.seed,
    )

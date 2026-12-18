"""Tests for Othello MCTS Arena."""

from __future__ import annotations

from fastapi.testclient import TestClient

from othello_mcts_arena.api import app
from othello_mcts_arena.core import (
    PRESETS,
    choose_ai_move,
    get_legal_moves,
    opening_board,
)

client = TestClient(app)


def test_opening_legal_moves() -> None:
    b = opening_board()
    moves = get_legal_moves(b, 1)
    assert len(moves) == 4


def test_alphabeta_takes_available_corner() -> None:
    p = PRESETS["corner_fight"]
    res = choose_ai_move(p["board"], p["player"], engine="alphabeta", depth_or_iters=2)
    assert res["move"] == [0, 0]


def test_mcts_returns_legal_move_with_visits() -> None:
    b = opening_board()
    legal = get_legal_moves(b, 1)
    res = choose_ai_move(b, 1, engine="mcts", depth_or_iters=40, seed=42)
    assert res["move"] in legal
    assert sum(c["visits"] for c in res["candidates"]) == 40


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    assert "opening" in client.get("/api/presets").json()["presets"]
    b = opening_board()
    r = client.post("/api/ai-move", json={"board": b, "player": 1, "engine": "alphabeta", "depth_or_iters": 2})
    assert r.status_code == 200
    assert r.json()["move"] is not None

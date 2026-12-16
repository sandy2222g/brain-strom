"""Tests for Markov Decision Gridworld."""

from __future__ import annotations

from fastapi.testclient import TestClient

from markov_decision_gridworld.api import app
from markov_decision_gridworld.core import PRESETS, run_q_learning, solve_mdp

client = TestClient(app)


def test_value_iteration_converges_on_4x3() -> None:
    grid = PRESETS["classic_4x3"]["grid"]
    res = solve_mdp(grid, algorithm="value_iteration", gamma=0.9, noise=0.2)
    assert res["converged"] is True
    # Cell (0, 2) is directly left of +1.0 goal -> should point Right
    assert res["policy"][0][2] == "R"
    assert res["values"][0][2] > 0.5


def test_policy_iteration_matches_value_iteration() -> None:
    grid = PRESETS["classic_4x3"]["grid"]
    vi = solve_mdp(grid, algorithm="value_iteration", gamma=0.9, noise=0.2)
    pi = solve_mdp(grid, algorithm="policy_iteration", gamma=0.9, noise=0.2)
    assert pi["converged"] is True
    assert pi["policy"] == vi["policy"]


def test_q_learning_improves_returns() -> None:
    grid = PRESETS["classic_4x3"]["grid"]
    res = run_q_learning(grid, episodes=300, alpha=0.2, gamma=0.9, epsilon=0.1, seed=42)
    early_avg = sum(res["episode_returns"][:30]) / 30.0
    late_avg = sum(res["episode_returns"][-30:]) / 30.0
    assert late_avg > early_avg


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "cliff_walking" in presets
    r = client.post("/api/solve", json={"grid": presets["classic_4x3"]["grid"], "algorithm": "value_iteration"})
    assert r.status_code == 200
    assert r.json()["converged"] is True

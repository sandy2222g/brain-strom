"""Tests for A* / Dijkstra / JPS Pathfinding Lab."""

from __future__ import annotations

from fastapi.testclient import TestClient

from a_star_dijkstra_jps_lab.api import app
from a_star_dijkstra_jps_lab.core import PRESETS, solve_path

client = TestClient(app)


def test_all_three_algorithms_find_optimal_path() -> None:
    p = PRESETS["open_field"]
    d = solve_path(p["grid"], p["start"], p["goal"], algorithm="dijkstra")
    a = solve_path(p["grid"], p["start"], p["goal"], algorithm="astar")
    j = solve_path(p["grid"], p["start"], p["goal"], algorithm="jps")

    assert d["stats"]["path_cost"] == a["stats"]["path_cost"] == j["stats"]["path_cost"]
    assert a["stats"]["nodes_expanded"] <= d["stats"]["nodes_expanded"]
    assert j["stats"]["nodes_expanded"] <= a["stats"]["nodes_expanded"]


def test_blocked_goal_returns_no_path() -> None:
    grid = [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
    res = solve_path(grid, [0, 0], [0, 2], algorithm="astar", allow_diagonal=False)
    assert res["path"] == []


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "u_trap" in presets
    p = presets["u_trap"]
    r = client.post("/api/solve", json={"grid": p["grid"], "start": p["start"], "goal": p["goal"], "algorithm": "astar"})
    assert r.status_code == 200
    assert r.json()["path_length"] > 0

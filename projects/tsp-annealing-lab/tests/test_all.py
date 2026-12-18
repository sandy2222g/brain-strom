"""Tests for TSP Annealing Lab."""

from __future__ import annotations

from fastapi.testclient import TestClient

from tsp_annealing_lab.api import app
from tsp_annealing_lab.core import PRESETS, solve_tsp

client = TestClient(app)


def test_circle_preset_and_valid_permutation() -> None:
    cities = PRESETS["circle_20"]["cities"]
    res = solve_tsp(cities, algorithm="nearest_neighbor")
    assert sorted(res["tour"]) == list(range(20))
    # Perimeter of circle radius 100 is ~628.3
    assert res["best_length"] < 640.0


def test_two_opt_monotonically_non_increasing() -> None:
    cities = PRESETS["random_30"]["cities"]
    res = solve_tsp(cities, algorithm="two_opt", steps=200)
    assert res["best_length"] <= res["initial_length"]
    lens = [t["best_len"] for t in res["trace"]]
    assert lens == sorted(lens, reverse=True)


def test_annealing_improves_over_random() -> None:
    cities = PRESETS["random_30"]["cities"]
    res = solve_tsp(cities, algorithm="annealing", seed=42, steps=800)
    assert sorted(res["tour"]) == list(range(30))
    assert res["best_length"] < res["initial_length"]


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "circle_20" in presets
    r = client.post("/api/solve", json={"cities": presets["grid_16"]["cities"], "algorithm": "annealing"})
    assert r.status_code == 200
    assert sorted(r.json()["tour"]) == list(range(16))

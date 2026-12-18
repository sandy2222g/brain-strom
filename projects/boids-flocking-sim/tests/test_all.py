"""Tests for Boids Flocking Simulator."""

from __future__ import annotations

import math

from fastapi.testclient import TestClient

from boids_flocking_sim.api import app
from boids_flocking_sim.core import (
    _toroidal_delta,
    build_spatial_hash,
    init_flock,
    query_neighbors_spatial,
    step_flock,
)

client = TestClient(app)


def test_spatial_hash_matches_brute_force() -> None:
    state = init_flock("tight_flock", count=30, seed=7)
    boids = state["boids"]
    w, h = state["width"], state["height"]
    radius = 55.0
    grid = build_spatial_hash(boids, radius)

    for i, b in enumerate(boids):
        nbrs_spatial, _ = query_neighbors_spatial(boids, grid, i, radius, w, h)
        nbrs_brute = []
        for j, o in enumerate(boids):
            if i == j:
                continue
            dx = _toroidal_delta(o["x"] - b["x"], w)
            dy = _toroidal_delta(o["y"] - b["y"], h)
            if math.hypot(dx, dy) <= radius:
                nbrs_brute.append(j)
        assert set(nbrs_spatial) == set(nbrs_brute)


def test_toroidal_wrap_keeps_bounds() -> None:
    state = init_flock("tight_flock", count=20, seed=1)
    res = step_flock(state, steps=10)
    for b in res["state"]["boids"]:
        assert 0.0 <= b["x"] < 600.0
        assert 0.0 <= b["y"] < 400.0


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    assert "tight_flock" in client.get("/api/presets").json()["presets"]
    state = client.post("/api/init", json={"preset": "tight_flock", "count": 20}).json()["state"]
    r = client.post("/api/step", json={"state": state, "steps": 2})
    assert r.status_code == 200
    assert "polarization" in r.json()["metrics"]

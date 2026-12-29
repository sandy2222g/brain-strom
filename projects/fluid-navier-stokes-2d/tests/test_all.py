"""Tests for Fluid Navier-Stokes 2D."""

from __future__ import annotations

import math

from fastapi.testclient import TestClient

from fluid_navier_stokes_2d.api import app
from fluid_navier_stokes_2d.core import init_fluid, project_velocity, step_fluid

client = TestClient(app)


def test_zero_velocity_stays_zero() -> None:
    state = init_fluid("empty", size=16)
    res = step_fluid(state, steps=2)
    assert res["stats"]["kinetic_energy"] == 0.0
    assert res["stats"]["max_divergence"] == 0.0


def test_pressure_projection_reduces_divergence() -> None:
    state = init_fluid("twin_jets", size=16)
    u, v = state["u"], state["v"]
    div_before = max(
        abs(0.5 * (u[r][c + 1] - u[r][c - 1] + v[r + 1][c] - v[r - 1][c]))
        for r in range(1, 15)
        for c in range(1, 15)
    )
    div_after = project_velocity(u, v, state["obstacles"])
    assert div_after < div_before


def test_dye_advects_without_nan_and_obstacles_block_flow() -> None:
    state = init_fluid("karman_vortex", size=16)
    res = step_fluid(state, steps=3)
    assert not math.isnan(res["stats"]["kinetic_energy"])
    # Interior obstacle cells remain zero velocity
    obs = res["state"]["obstacles"]
    for r in range(1, 15):
        for c in range(1, 15):
            if obs[r][c]:
                assert res["velocity_u"][r][c] == 0.0
                assert res["velocity_v"][r][c] == 0.0


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    assert "twin_jets" in client.get("/api/presets").json()["presets"]
    state = client.post("/api/init", json={"preset": "twin_jets", "size": 16}).json()["state"]
    r = client.post("/api/step", json={"state": state, "steps": 1})
    assert r.status_code == 200
    assert "max_divergence" in r.json()["stats"]


def test_non_finite_step_params_rejected() -> None:
    state = client.post("/api/init", json={"preset": "empty", "size": 8}).json()["state"]
    assert client.post("/api/step", json={"state": state, "dt": "nan"}).status_code == 422
    assert client.post("/api/step", json={"state": state, "viscosity": "inf"}).status_code == 422
    assert client.post("/api/step", json={"state": state, "diffusion": "nan"}).status_code == 422


def test_index_resilience_and_a11y() -> None:
    html = client.get("/").text
    assert "AbortController" in html
    assert 'aria-live="polite"' in html
    assert "res.ok" in html
    assert "prefers-color-scheme: dark" in html

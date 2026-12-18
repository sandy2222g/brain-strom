"""Tests for N-Body Orbital Sandbox."""

from __future__ import annotations

from fastapi.testclient import TestClient

from nbody_orbital_sandbox.api import app
from nbody_orbital_sandbox.core import PRESETS, simulate_nbody

client = TestClient(app)


def test_verlet_conserves_energy_better_than_euler() -> None:
    p = PRESETS["sun_earth_moon"]
    verlet = simulate_nbody(p["bodies"], dt=0.02, steps=200, integrator="verlet", G=p["G"], softening=p["softening"])
    euler = simulate_nbody(p["bodies"], dt=0.02, steps=200, integrator="euler", G=p["G"], softening=p["softening"])

    v_drift = abs(verlet["frames"][-1]["total_e"] - verlet["frames"][0]["total_e"])
    e_drift = abs(euler["frames"][-1]["total_e"] - euler["frames"][0]["total_e"])
    assert v_drift < e_drift


def test_figure8_stays_bounded() -> None:
    p = PRESETS["figure8"]
    res = simulate_nbody(p["bodies"], dt=p["dt"], steps=150, integrator="verlet", G=p["G"], softening=p["softening"])
    for b in res["frames"][-1]["bodies"]:
        assert abs(b["x"]) < 3.0
        assert abs(b["y"]) < 3.0


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "binary_star" in presets
    p = presets["binary_star"]
    r = client.post("/api/simulate", json={"bodies": p["bodies"], "dt": p["dt"], "steps": 50, "integrator": "verlet"})
    assert r.status_code == 200
    assert len(r.json()["frames"]) == 51

"""Tests for CPU Pipeline Simulator."""

from __future__ import annotations

from fastapi.testclient import TestClient

from cpu_pipeline_sim.api import app
from cpu_pipeline_sim.core import PRESETS, simulate_pipeline

client = TestClient(app)


def test_forwarding_eliminates_alu_raw_stalls() -> None:
    asm = PRESETS["raw_hazard"]["assembly"]
    with_fwd = simulate_pipeline(asm, forwarding_enabled=True)
    no_fwd = simulate_pipeline(asm, forwarding_enabled=False)
    assert with_fwd["stats"]["stalls"] == 0
    assert no_fwd["stats"]["stalls"] > 0
    assert with_fwd["registers"]["R3"] == 13
    assert no_fwd["registers"]["R3"] == 13


def test_load_use_inserts_one_stall_even_with_forwarding() -> None:
    asm = PRESETS["load_use"]["assembly"]
    res = simulate_pipeline(asm, forwarding_enabled=True)
    assert res["stats"]["stalls"] == 1
    assert res["registers"]["R2"] == 15
    assert res["memory"]["4"] == 15


def test_branch_loop_and_flush() -> None:
    asm = PRESETS["branch_loop"]["assembly"]
    res = simulate_pipeline(asm, forwarding_enabled=True)
    assert res["stats"]["flushes"] >= 2
    assert res["registers"]["R2"] == 6  # 3 + 2 + 1


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "raw_hazard" in presets
    r = client.post("/api/simulate", json={"assembly": presets["raw_hazard"]["assembly"], "forwarding_enabled": True})
    assert r.status_code == 200
    assert r.json()["registers"]["R3"] == 13

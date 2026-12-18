"""Tests for Wave Function Collapse Studio."""

from __future__ import annotations

from fastapi.testclient import TestClient

from wave_function_collapse_studio.api import app
from wave_function_collapse_studio.core import PRESETS, generate_wfc

client = TestClient(app)


def test_deterministic_seed_and_zero_violations() -> None:
    r1 = generate_wfc("circuit_traces", width=6, height=6, seed=42)
    r2 = generate_wfc("circuit_traces", width=6, height=6, seed=42)
    assert r1["stats"]["solved"] is True
    assert r1["grid"] == r2["grid"]

    tiles = PRESETS["circuit_traces"]["tiles"]
    compat = PRESETS["circuit_traces"]["compat"]
    grid = r1["grid"]
    for r in range(6):
        for c in range(6):
            if c + 1 < 6:
                s_e = tiles[grid[r][c]]["sockets"][1]
                s_w = tiles[grid[r][c + 1]]["sockets"][3]
                assert s_w in compat[s_e]


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    assert "circuit_traces" in client.get("/api/presets").json()["presets"]
    r = client.post("/api/generate", json={"preset": "dungeon_rooms", "width": 5, "height": 5, "seed": 7})
    assert r.status_code == 200
    assert r.json()["stats"]["solved"] is True

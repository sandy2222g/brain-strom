"""Tests for Raycaster Dungeon Studio."""

from __future__ import annotations

from fastapi.testclient import TestClient

from raycaster_dungeon_studio.api import app
from raycaster_dungeon_studio.core import PRESETS, render_frame, step_player

client = TestClient(app)


def test_dda_hits_expected_wall_and_fisheye_correction() -> None:
    # Flat wall at x=4, player at x=1.5, y=2.5 facing 0 deg
    grid = [
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
    ]
    player = {"x": 1.5, "y": 2.5, "angle": 0.0, "fov_deg": 60.0}
    res = render_frame(grid, player, fov_deg=60.0, width=9)
    # Center ray and nearby rays hitting the flat x=4 wall should have perp_dist == 2.5
    center = res["columns"][4]
    assert center["dist"] == 2.5
    assert center["side"] == "EW"
    assert res["columns"][3]["dist"] == 2.5
    assert res["columns"][5]["dist"] == 2.5


def test_collision_prevents_walking_through_walls() -> None:
    grid = PRESETS["arena"]["grid"]
    # Near top wall at y=1.25, facing up (270 deg)
    player = {"x": 3.5, "y": 1.25, "angle": 270.0, "fov_deg": 60.0}
    for _ in range(10):
        player = step_player(grid, player, "forward", dt=0.2)
    assert player["y"] >= 1.2


def test_wall_sliding_along_axis_aligned_wall() -> None:
    grid = [
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
    ]
    # Player near top wall (y=1.21) moving diagonally up-right (315 deg)
    player = {"x": 1.5, "y": 1.21, "angle": 315.0, "fov_deg": 60.0}
    nxt = step_player(grid, player, "forward", dt=0.2)
    assert nxt["x"] > 1.5
    assert nxt["y"] == 1.21


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "arena" in presets

    arena = presets["arena"]
    r = client.post("/api/render", json={"grid": arena["grid"], "player": arena["player"], "width": 20})
    assert r.status_code == 200
    assert len(r.json()["columns"]) == 20

    s = client.post("/api/step", json={"grid": arena["grid"], "player": arena["player"], "action": "forward"})
    assert s.status_code == 200
    assert s.json()["player"]["x"] > arena["player"]["x"]

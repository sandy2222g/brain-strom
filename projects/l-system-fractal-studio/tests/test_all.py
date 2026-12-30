"""Tests for L-System Fractal Studio."""

from __future__ import annotations

from fastapi.testclient import TestClient

from l_system_fractal_studio.api import app
from l_system_fractal_studio.core import (
    generate_lsystem,
    interpret_turtle,
    rewrite_lsystem,
)

client = TestClient(app)


def test_koch_curve_iteration_1() -> None:
    out = rewrite_lsystem("F", {"F": "F+F--F+F"}, 1)
    assert out == "F+F--F+F"


def test_bracket_stack_restores_exact_pose() -> None:
    res = interpret_turtle("F[+F]-F", angle_deg=90.0, step_len=10.0)
    segs = res["segments"]
    assert len(segs) == 3
    # First segment: (0,0) -> (0,-10)
    # Branch: (0,-10) -> (10,-10)
    # After ']': restored to (0,-10), turned -90 -> (-10,-10)
    assert segs[2]["x1"] == 0.0
    assert segs[2]["y1"] == -10.0
    assert res["stats"]["max_depth"] == 1


def test_max_segments_guard_and_bounds() -> None:
    res = generate_lsystem("F", {"F": "FF"}, iterations=10, max_segments=25)
    assert res["stats"]["segment_count"] == 25
    assert res["stats"]["capped"] is True
    b = res["bounds"]
    for s in res["segments"]:
        assert b["min_x"] <= s["x2"] <= b["max_x"]
        assert b["min_y"] <= s["y2"] <= b["max_y"]


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "plant" in presets
    p = presets["plant"]
    r = client.post("/api/generate", json=p)
    assert r.status_code == 200
    assert r.json()["stats"]["segment_count"] > 0


def test_non_finite_params_rejected() -> None:
    assert client.post("/api/generate", json={"axiom": "F", "rules": {}, "angle_deg": "nan"}).status_code == 422
    assert client.post("/api/generate", json={"axiom": "F", "rules": {}, "step_len": "inf"}).status_code == 422


def test_index_resilience_and_a11y() -> None:
    html = client.get("/").text
    assert "AbortController" in html
    assert 'aria-live="polite"' in html
    assert "res.ok" in html
    assert "prefers-color-scheme: dark" in html

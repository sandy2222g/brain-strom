"""Tests for Bezier Spline Studio."""

from __future__ import annotations

from fastapi.testclient import TestClient

from bezier_spline_studio.api import app
from bezier_spline_studio.core import PRESETS, evaluate_spline

client = TestClient(app)


def test_bezier_endpoints_and_midpoint() -> None:
    pts = [{"x": 0.0, "y": 0.0}, {"x": 100.0, "y": 200.0}]
    res0 = evaluate_spline(pts, mode="bezier", t=0.0)
    res1 = evaluate_spline(pts, mode="bezier", t=1.0)
    res_mid = evaluate_spline(pts, mode="bezier", t=0.5)
    assert res0["point_at_t"] == {"x": 0.0, "y": 0.0}
    assert res1["point_at_t"] == {"x": 100.0, "y": 200.0}
    assert res_mid["point_at_t"] == {"x": 50.0, "y": 100.0}


def test_collinear_arc_length_equals_euclidean_distance() -> None:
    pts = [{"x": 0.0, "y": 0.0}, {"x": 30.0, "y": 40.0}]
    res = evaluate_spline(pts, mode="bezier", t=0.5, samples=50)
    assert abs(res["arc_length"] - 50.0) < 1e-3


def test_catmull_rom_interpolates_interior_points() -> None:
    pts = PRESETS["catmull_track"]["points"]
    res0 = evaluate_spline(pts, mode="catmull_rom", t=0.0)
    assert res0["point_at_t"]["x"] == pts[1]["x"]
    assert res0["point_at_t"]["y"] == pts[1]["y"]


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "cubic_s" in presets
    p = presets["cubic_s"]
    r = client.post("/api/evaluate", json={"points": p["points"], "mode": p["mode"], "t": 0.5})
    assert r.status_code == 200
    assert r.json()["arc_length"] > 0.0


def test_non_finite_t_and_tension_rejected() -> None:
    pts = PRESETS["cubic_s"]["points"]
    assert client.post("/api/evaluate", json={"points": pts, "t": "nan"}).status_code == 422
    assert client.post("/api/evaluate", json={"points": pts, "tension": "inf"}).status_code == 422


def test_index_resilience_and_a11y() -> None:
    html = client.get("/").text
    assert "AbortController" in html
    assert 'aria-live="polite"' in html
    assert "res.ok" in html
    assert "prefers-color-scheme: dark" in html

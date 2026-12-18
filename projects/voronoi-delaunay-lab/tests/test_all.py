"""Tests for Voronoi Delaunay Lab."""

from __future__ import annotations

from fastapi.testclient import TestClient

from voronoi_delaunay_lab.api import app
from voronoi_delaunay_lab.core import PRESETS, compute_delaunay_voronoi, in_circumcircle

client = TestClient(app)


def test_empty_circumcircle_property_holds() -> None:
    pts = PRESETS["random_20"]["points"]
    res = compute_delaunay_voronoi(pts)
    coords = [(p["x"], p["y"]) for p in pts]
    for tri in res["triangles"]:
        tri_pts = (coords[tri[0]], coords[tri[1]], coords[tri[2]])
        for idx, pt in enumerate(coords):
            if idx not in tri:
                assert not in_circumcircle(pt, tri_pts)


def test_handles_fewer_than_three_points() -> None:
    res = compute_delaunay_voronoi([{"x": 10.0, "y": 20.0}, {"x": 30.0, "y": 40.0}])
    assert res["triangles"] == []
    assert res["voronoi_edges"] == []


def test_api_endpoints() -> None:
    assert client.get("/").status_code == 200
    presets = client.get("/api/presets").json()["presets"]
    assert "perturbed_grid" in presets
    r = client.post("/api/compute", json={"points": presets["perturbed_grid"]["points"]})
    assert r.status_code == 200
    assert r.json()["stats"]["triangles"] > 0

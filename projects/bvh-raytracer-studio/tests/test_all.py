from fastapi.testclient import TestClient

from bvh_raytracer_studio.api import PRESETS, app
from bvh_raytracer_studio.core import Sphere, Vec3, render_scene

c = TestClient(app)


def test_bvh_matches_brute_force_and_reduces_prim_tests() -> None:
    spheres = [Sphere(Vec3(*s["center"]), s["radius"], s["color"], s["reflect"]) for s in PRESETS["sphere-grid"]]
    bvh_res = render_scene(spheres, width=24, height=18, max_bounces=1, use_bvh=True)
    brute_res = render_scene(spheres, width=24, height=18, max_bounces=1, use_bvh=False)
    assert bvh_res["pixels_rgb"] == brute_res["pixels_rgb"]
    assert bvh_res["stats"]["ray_prim_tests"] < brute_res["stats"]["ray_prim_tests"]


def test_api_endpoints() -> None:
    assert c.get("/health").json() == {"status": "ok"}
    assert c.get("/").status_code == 200
    presets = c.get("/presets").json()["presets"]
    r = c.post("/render", json={"scene": presets["cornell-spheres"], "width": 20, "height": 16}).json()
    assert len(r["pixels_rgb"]) == 20 * 16 and r["bvh_nodes"]


def test_non_finite_radius_rejected() -> None:
    bad = [{"center": [0, 0, 0], "radius": "nan", "color": [1, 0, 0], "reflect": 0.2}]
    assert c.post("/render", json={"scene": bad}).status_code == 422


def test_index_resilience_and_a11y() -> None:
    html = c.get("/").text
    assert "AbortController" in html
    assert 'aria-live="polite"' in html
    assert "r.ok" in html
    assert "prefers-color-scheme: dark" in html

from fastapi.testclient import TestClient

from verlet_cloth_physics.api import app
from verlet_cloth_physics.core import init_cloth, step_cloth

c = TestClient(app)


def test_cloth_gravity_and_tearing() -> None:
    st = init_cloth("curtain", rows=4, cols=4, spacing=20.0)
    pinned_y = st["particles"][0]["y"]
    unpinned_y = st["particles"][-1]["y"]
    res = step_cloth(st, steps=5)
    assert res["state"]["particles"][0]["y"] == pinned_y
    assert res["state"]["particles"][-1]["y"] > unpinned_y
    torn_res = step_cloth(st, gravity=5000.0, tear_ratio=1.01, steps=5)
    assert torn_res["stats"]["torn_springs"] > 0


def test_api_endpoints() -> None:
    assert c.get("/health").json() == {"status": "ok"}
    assert c.get("/").status_code == 200
    assert c.get("/presets").json()["presets"]
    st = c.post("/init", json={"preset": "flag"}).json()
    res = c.post("/step", json={"state": st, "steps": 3}).json()
    assert res["state"]["tick"] == 3 and res["stats"]["active_springs"] > 0

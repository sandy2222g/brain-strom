import pytest
from fastapi.testclient import TestClient

from aspectscale.api import app
from aspectscale.core import AspectError, scale_dimensions

c = TestClient(app)


def test_scale():
    r = scale_dimensions(1920, 1080, target_width=1280)
    assert r["ratio"] == "16:9" and r["height"] == 720


def test_invalid():
    with pytest.raises(AspectError):
        scale_dimensions(0, 1080)


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/scale", json={"width": 1600, "height": 900, "target_height": 450}).json()["width"] == 800
    assert c.get("/").status_code == 200

import pytest
from fastapi.testclient import TestClient

from tidewin.api import app
from tidewin.core import TideError, find_windows

c = TestClient(app)


def test_find_windows():
    pts = [{"time": 0, "height": 0.5}, {"time": 6, "height": 2.5}, {"time": 12, "height": 0.5}]
    r = find_windows(pts, 1.5)
    assert len(r["windows"]) == 1 and r["windows"][0]["start"] < 6 < r["windows"][0]["end"]


def test_validation():
    with pytest.raises(TideError):
        find_windows([{"time": 0, "height": 1}], 1.0)


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    body = {"points": [{"time": 0, "height": 0}, {"time": 6, "height": 2}], "min_depth": 1}
    assert c.post("/api/window", json=body).status_code == 200
    assert c.get("/").status_code == 200

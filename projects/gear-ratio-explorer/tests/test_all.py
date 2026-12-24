import pytest
from fastapi.testclient import TestClient

from gearratio.api import app
from gearratio.core import GearError, ratio_matrix

c = TestClient(app)


def test_ratio_matrix():
    r = ratio_matrix([50], [25], wheel_mm=2000, cadence=60)
    assert r["rows"][0]["cells"][0]["ratio"] == 2.0


def test_validation():
    with pytest.raises(GearError):
        ratio_matrix([], [11])


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/ratios", json={"chainrings": [50], "cogs": [11, 28]}).status_code == 200
    assert c.get("/").status_code == 200

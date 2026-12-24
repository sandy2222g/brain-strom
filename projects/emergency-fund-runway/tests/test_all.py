import pytest
from fastapi.testclient import TestClient

from fundrunway.api import app
from fundrunway.core import RunwayError, compute_runway

c = TestClient(app)


def test_compute_runway():
    r = compute_runway(12000, [1500, 500], [500])
    assert r["months"] == 6.0 and r["scenarios"][0]["months"] == 8.0


def test_validation():
    with pytest.raises(RunwayError):
        compute_runway(-1, [100])


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/runway", json={"savings": 6000, "monthly_costs": [2000]}).json()["months"] == 3.0
    assert c.get("/").status_code == 200

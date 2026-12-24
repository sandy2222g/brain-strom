import pytest
from fastapi.testclient import TestClient

from cableplan.api import app
from cableplan.core import CableError, plan_cable

c = TestClient(app)


def test_plan_cable():
    r = plan_cable([{"len": 10, "bends": 2}, {"len": 10, "bends": 0}], slack_pct=10, waste_pct=0, bend_allowance=0.5)
    assert r["base_length"] == 20.0 and r["bend_total"] == 1.0 and r["cut_length"] == 23.1


def test_validation():
    with pytest.raises(CableError):
        plan_cable([])


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    r = c.post("/api/plan", json={"segments": [{"len": 15, "bends": 2}]})
    assert r.status_code == 200 and r.json()["spool_count"] == 1
    assert c.get("/").status_code == 200

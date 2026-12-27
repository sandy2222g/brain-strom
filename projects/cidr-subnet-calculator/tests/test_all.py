import pytest
from fastapi.testclient import TestClient

from cidrcalc.api import app
from cidrcalc.core import CidrError, describe_cidr

c = TestClient(app)


def test_describe_cidr():
    r = describe_cidr("192.168.1.0/24")
    assert r["network"] == "192.168.1.0" and r["usable_hosts"] == 254


def test_invalid():
    with pytest.raises(CidrError):
        describe_cidr("not-a-cidr")


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    assert c.post("/api/subnet", json={"cidr": "10.0.0.0/30"}).json()["usable_hosts"] == 2
    assert c.get("/").status_code == 200

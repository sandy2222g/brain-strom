import pytest
from fastapi.testclient import TestClient
from macinsp.api import app
from macinsp.core import inspect_mac

client = TestClient(app)


def test_inspect_all_formats_and_flags():
    for sample in ("02:1a:2b:3c:4d:5e", "02-1A-2B-3C-4D-5E", "021a.2b3c.4d5e", "021a2b3c4d5e"):
        res = inspect_mac(sample)
        assert res["colon"] == "02:1A:2B:3C:4D:5E"
        assert res["hyphen"] == "02-1A-2B-3C-4D-5E"
        assert res["cisco"] == "021A.2B3C.4D5E"
        assert res["bare"] == "021A2B3C4D5E"
        assert res["oui"] == "02:1A:2B"
        assert res["is_locally_administered"] is True
        assert res["is_multicast"] is False
        assert res["is_broadcast"] is False

    bc = inspect_mac("ff:ff:ff:ff:ff:ff")
    assert bc["is_broadcast"] is True
    assert bc["is_multicast"] is True


def test_invalid_mac_raises():
    with pytest.raises(ValueError):
        inspect_mac("")
    with pytest.raises(ValueError):
        inspect_mac("00:11:22:33:44:zz")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/inspect", json={"mac": "aa-bb-cc-dd-ee-ff"})
    assert ok.status_code == 200
    assert ok.json()["cisco"] == "AABB.CCDD.EEFF"

    assert client.post("/inspect", json={"mac": "bad"}).status_code == 400

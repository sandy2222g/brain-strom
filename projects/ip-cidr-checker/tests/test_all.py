import pytest
from fastapi.testclient import TestClient
from ipcidrchk.api import app
from ipcidrchk.core import check_ip_in_cidrs

client = TestClient(app)


def test_ipv4_and_ipv6_membership():
    v4 = check_ip_in_cidrs("192.168.1.42", ["10.0.0.0/8", "192.168.1.0/24", "2001:db8::/32"])
    assert v4["matched"] is True
    assert v4["version"] == 4
    assert v4["matches"] == ["192.168.1.0/24"]

    v6 = check_ip_in_cidrs("2001:db8::1", ["192.168.0.0/16", "2001:db8::/32"])
    assert v6["matched"] is True
    assert v6["version"] == 6
    assert v6["matches"] == ["2001:db8::/32"]


def test_invalid_cidrs_and_errors():
    res = check_ip_in_cidrs("10.0.0.5", ["not-a-cidr", "10.0.0.0/24", ""])
    assert res["matched"] is True
    assert res["invalid_cidrs"] == ["not-a-cidr"]

    with pytest.raises(ValueError):
        check_ip_in_cidrs("999.1.1.1", ["10.0.0.0/8"])
    with pytest.raises(ValueError):
        check_ip_in_cidrs("10.0.0.1", ["   "])


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/check", json={"ip": "10.1.2.3", "cidrs_text": "10.0.0.0/8, bad"})
    assert ok.status_code == 200
    assert ok.json()["matched"] is True
    assert ok.json()["invalid_cidrs"] == ["bad"]

    assert client.post("/check", json={"ip": "invalid", "cidrs_text": "10.0.0.0/8"}).status_code == 400

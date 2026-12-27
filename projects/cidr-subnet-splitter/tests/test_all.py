import pytest
from cidrsplit.api import app
from cidrsplit.core import split_subnet
from fastapi.testclient import TestClient

client = TestClient(app)


def test_split_ipv4_and_ipv6():
    v4 = split_subnet("192.168.1.0/24", 26)
    assert v4["subnet_count"] == 4
    assert v4["hosts_per_subnet"] == 64
    assert v4["subnets"][0]["cidr"] == "192.168.1.0/26"
    assert v4["subnets"][-1]["cidr"] == "192.168.1.192/26"

    v6 = split_subnet("2001:db8::/32", 34)
    assert v6["subnet_count"] == 4


def test_invalid_inputs():
    with pytest.raises(ValueError):
        split_subnet("bad-cidr", 26)
    with pytest.raises(ValueError):
        split_subnet("192.168.1.0/24", 24)
    with pytest.raises(ValueError):
        split_subnet("10.0.0.0/8", 24)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/split", json={"cidr": "10.0.0.0/24", "new_prefix": 25})
    assert ok.status_code == 200
    assert ok.json()["subnet_count"] == 2

    assert client.post("/split", json={"cidr": "10.0.0.0/24", "new_prefix": 16}).status_code == 400

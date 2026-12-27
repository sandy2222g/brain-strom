import pytest
from fastapi.testclient import TestClient
from ipclassify.api import app
from ipclassify.core import classify_ip

client = TestClient(app)


def test_classify_ipv4_and_ipv6():
    lo = classify_ip("127.0.0.1")
    assert lo["version"] == 4
    assert lo["flags"]["loopback"] is True

    priv = classify_ip("192.168.1.1")
    assert priv["flags"]["private"] is True

    pub = classify_ip("8.8.8.8")
    assert pub["flags"]["global"] is True

    v6 = classify_ip("::1")
    assert v6["version"] == 6
    assert v6["flags"]["loopback"] is True


def test_invalid_ip_raises():
    with pytest.raises(ValueError):
        classify_ip("999.0.0.1")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/classify", json={"ip": "10.0.0.1"})
    assert ok.status_code == 200
    assert ok.json()["flags"]["private"] is True

    assert client.post("/classify", json={"ip": "bad"}).status_code == 400

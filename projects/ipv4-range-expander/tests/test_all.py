import pytest
from fastapi.testclient import TestClient
from ipv4exp.api import app
from ipv4exp.core import summarize_range

client = TestClient(app)


def test_single_and_aligned_ranges():
    single = summarize_range("10.0.0.1", "10.0.0.1")
    assert single["total_addresses"] == 1
    assert single["cidrs"] == ["10.0.0.1/32"]

    slash24 = summarize_range("192.168.1.0", "192.168.1.255")
    assert slash24["total_addresses"] == 256
    assert slash24["cidrs"] == ["192.168.1.0/24"]


def test_unaligned_range_multiple_cidrs():
    res = summarize_range("192.168.1.10", "192.168.1.25")
    assert res["total_addresses"] == 16
    assert res["cidr_count"] > 1


def test_invalid_or_reversed_range_raises():
    with pytest.raises(ValueError):
        summarize_range("192.168.1.10", "192.168.1.5")
    with pytest.raises(ValueError):
        summarize_range("bad-ip", "192.168.1.5")
    with pytest.raises(ValueError):
        summarize_range("192.168.1.1", "999.0.0.1")


def test_api_health_index_and_summarize():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/summarize", json={"start_ip": "10.0.0.0", "end_ip": "10.0.0.3"})
    assert ok.status_code == 200
    assert ok.json()["cidrs"] == ["10.0.0.0/30"]

    bad = client.post("/summarize", json={"start_ip": "10.0.0.5", "end_ip": "10.0.0.1"})
    assert bad.status_code == 400

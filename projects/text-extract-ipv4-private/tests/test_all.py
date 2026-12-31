from __future__ import annotations

from fastapi.testclient import TestClient

from ipv4priv.api import app
from ipv4priv.core import partition_ipv4

client = TestClient(app)


def test_partition_ipv4() -> None:
    text = "192.168.1.1 10.0.0.2 8.8.8.8 192.168.1.1 1.1.1.1 999.1.1.1"
    assert partition_ipv4(text) == {
        "private": ["192.168.1.1", "10.0.0.2"],
        "public": ["8.8.8.8", "1.1.1.1"],
        "total": 4,
    }


def test_api_health_index_and_partition() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "IPv4 Private / Public Partition" in idx.text

    ok = client.post("/partition", json={"text": "127.0.0.1 and 8.8.4.4"})
    assert ok.status_code == 200
    assert ok.json() == {"private": ["127.0.0.1"], "public": ["8.8.4.4"], "total": 2}

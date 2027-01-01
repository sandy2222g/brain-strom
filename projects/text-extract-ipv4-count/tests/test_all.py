from __future__ import annotations

from fastapi.testclient import TestClient

from ipv4cnt.api import app
from ipv4cnt.core import count_ipv4

client = TestClient(app)


def test_count_ipv4_sorted() -> None:
    text = "10.0.0.2 192.168.1.1 10.0.0.2 8.8.8.8 10.0.0.2 192.168.1.1 999.0.0.1"
    res = count_ipv4(text)
    assert res == {
        "items": [
            {"ip": "10.0.0.2", "count": 3},
            {"ip": "192.168.1.1", "count": 2},
            {"ip": "8.8.8.8", "count": 1},
        ],
        "total": 6,
        "unique": 3,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "IPv4 Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "1.1.1.1 1.1.1.1 8.8.8.8"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"ip": "1.1.1.1", "count": 2}, {"ip": "8.8.8.8", "count": 1}],
        "total": 3,
        "unique": 2,
    }

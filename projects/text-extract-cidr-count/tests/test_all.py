from __future__ import annotations

from fastapi.testclient import TestClient

from cidrcnt.api import app
from cidrcnt.core import count_cidrs

client = TestClient(app)


def test_count_cidrs_sorted() -> None:
    text = "192.168.1.5/24 10.0.0.1/8 192.168.1.0/24 10.0.0.0/8 192.168.1.99/24 10.0.0.1/99"
    res = count_cidrs(text)
    assert res == {
        "items": [
            {"cidr": "192.168.1.0/24", "count": 3},
            {"cidr": "10.0.0.0/8", "count": 2},
        ],
        "total": 5,
        "unique": 2,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "CIDR Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "172.16.0.1/16 172.16.0.2/16"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"cidr": "172.16.0.0/16", "count": 2}],
        "total": 2,
        "unique": 1,
    }

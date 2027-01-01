from __future__ import annotations

from fastapi.testclient import TestClient

from ipv6cnt.api import app
from ipv6cnt.core import count_ipv6

client = TestClient(app)


def test_count_ipv6_sorted() -> None:
    text = "2001:0db8:0000:0000:0000:0000:0000:0001 2001:db8::1 ::1 2001:db8::1"
    res = count_ipv6(text)
    assert res == {
        "items": [
            {"ip": "2001:db8::1", "count": 3},
            {"ip": "::1", "count": 1},
        ],
        "total": 4,
        "unique": 2,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "IPv6 Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "fe80::1 FE80::1"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"ip": "fe80::1", "count": 2}],
        "total": 2,
        "unique": 1,
    }

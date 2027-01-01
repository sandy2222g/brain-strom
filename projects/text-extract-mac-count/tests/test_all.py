from __future__ import annotations

from fastapi.testclient import TestClient

from maccnt.api import app
from maccnt.core import count_macs

client = TestClient(app)


def test_count_macs_normalizes_and_sorts() -> None:
    text = "00:1a:2b:3c:4d:5e 00-1A-2B-3C-4D-5E aa11.bb22.cc33 001a.2b3c.4d5e"
    res = count_macs(text)
    assert res == {
        "items": [
            {"mac": "00:1A:2B:3C:4D:5E", "count": 3},
            {"mac": "AA:11:BB:22:CC:33", "count": 1},
        ],
        "total": 4,
        "unique": 2,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "MAC Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "aa11.bb22.cc33 AA:11:BB:22:CC:33"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"mac": "AA:11:BB:22:CC:33", "count": 2}],
        "total": 2,
        "unique": 1,
    }

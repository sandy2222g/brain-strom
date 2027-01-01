from __future__ import annotations

from fastapi.testclient import TestClient

from uuidcnt.api import app
from uuidcnt.core import count_uuids

client = TestClient(app)


def test_count_uuids_sorted() -> None:
    u1 = "550e8400-e29b-41d4-a716-446655440000"
    u2 = "6ba7b810-9dad-11d1-80b4-00c04fd430c8"
    text = f"{u1} {u1.upper()} {u2} {u1}"
    res = count_uuids(text)
    assert res == {
        "items": [{"uuid": u1, "count": 3}, {"uuid": u2, "count": 1}],
        "total": 4,
        "unique": 2,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "UUID Frequency Counter" in idx.text

    u = "550e8400-e29b-41d4-a716-446655440000"
    ok = client.post("/count", json={"text": f"{u} {u.upper()}"})
    assert ok.status_code == 200
    assert ok.json() == {"items": [{"uuid": u, "count": 2}], "total": 2, "unique": 1}

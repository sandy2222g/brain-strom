from __future__ import annotations

from fastapi.testclient import TestClient

from extuuid.api import app
from extuuid.core import extract_uuids

client = TestClient(app)


def test_extract_uuids_normalizes_and_dedupes() -> None:
    u1 = "550e8400-e29b-41d4-a716-446655440000"
    u2 = "6ba7b810-9dad-11d1-80b4-00c04fd430c8"
    text = f"a={u1} b={u1.upper()} c={u2} bad=zzzz"
    assert extract_uuids(text, unique=True) == {"uuids": [u1, u2], "count": 2}
    assert extract_uuids(text, unique=False)["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract UUIDs" in idx.text

    u = "550e8400-e29b-41d4-a716-446655440000"
    ok = client.post("/extract", json={"text": f"id={u}", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"uuids": [u], "count": 1}

import uuid

import pytest
from fastapi.testclient import TestClient
from uuidinsp.api import app
from uuidinsp.core import generate_uuids, inspect_uuid

client = TestClient(app)


def test_inspect_v4_and_nil():
    sample = str(uuid.uuid4())
    info = inspect_uuid(sample)
    assert info["canonical"] == sample
    assert info["version"] == 4
    assert info["is_nil"] is False

    nil = inspect_uuid("00000000-0000-0000-0000-000000000000")
    assert nil["is_nil"] is True
    assert nil["version"] is None


def test_inspect_invalid_raises():
    with pytest.raises(ValueError):
        inspect_uuid("not-a-uuid")
    with pytest.raises(ValueError):
        inspect_uuid("   ")


def test_generate_uuids_bounds_and_uniqueness():
    batch = generate_uuids(10)
    assert len(batch) == 10
    assert len(set(batch)) == 10
    with pytest.raises(ValueError):
        generate_uuids(0)
    with pytest.raises(ValueError):
        generate_uuids(101)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/inspect", json={"value": "550e8400-e29b-41d4-a716-446655440000"})
    assert ok.status_code == 200
    assert ok.json()["version"] == 4

    assert client.post("/inspect", json={"value": "bad"}).status_code == 400
    assert len(client.get("/generate?count=3").json()["uuids"]) == 3
    assert client.get("/generate?count=0").status_code == 400

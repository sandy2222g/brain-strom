from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from extjkeys.api import app
from extjkeys.core import extract_keys

client = TestClient(app)


def test_extract_keys_unique_and_all() -> None:
    raw = '{"user": {"id": 1, "name": "A"}, "items": [{"id": 2, "sku": "X"}]}'
    assert extract_keys(raw, unique=True) == {
        "keys": ["user", "id", "name", "items", "sku"],
        "count": 5,
    }
    assert extract_keys(raw, unique=False)["count"] == 6


def test_invalid_json_raises_value_error() -> None:
    with pytest.raises(ValueError):
        extract_keys("")
    with pytest.raises(ValueError):
        extract_keys("{bad}")


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract JSON Keys" in idx.text

    ok = client.post("/extract", json={"raw_json": '{"a": {"b": 1}}', "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"keys": ["a", "b"], "count": 2}

    bad = client.post("/extract", json={"raw_json": "nope"})
    assert bad.status_code == 400

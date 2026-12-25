from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from jkeylist.api import app
from jkeylist.core import list_json_paths

client = TestClient(app)


def test_nested_objects_and_arrays() -> None:
    raw = '{"user": {"name": "Alice"}, "items": [{"id": 1}], "tags": ["a"]}'
    res = list_json_paths(raw, include_arrays=True)
    assert res["paths"] == ["user", "user.name", "items", "items[].id", "tags", "tags[]"]
    assert res["unique_keys"] == ["user", "name", "items", "id", "tags"]
    assert res["path_count"] == 6


def test_exclude_arrays() -> None:
    raw = '{"user": {"name": "Alice"}, "items": [{"id": 1}]}'
    res = list_json_paths(raw, include_arrays=False)
    assert res["paths"] == ["user", "user.name", "items"]
    assert res["unique_keys"] == ["user", "name", "items"]


def test_invalid_json_raises_value_error() -> None:
    with pytest.raises(ValueError):
        list_json_paths("")
    with pytest.raises(ValueError):
        list_json_paths("{bad}")


def test_api_health_index_and_paths() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "JSON Keys" in idx.text

    ok = client.post("/paths", json={"raw_json": '{"a": {"b": 1}}'})
    assert ok.status_code == 200
    assert ok.json()["paths"] == ["a", "a.b"]

    bad = client.post("/paths", json={"raw_json": "nope"})
    assert bad.status_code == 400

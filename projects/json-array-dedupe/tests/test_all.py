from __future__ import annotations

from fastapi.testclient import TestClient

from jarrdedup.api import app
from jarrdedup.core import dedupe_array

client = TestClient(app)


def test_dedupe_primitives_and_dicts_by_value() -> None:
    res = dedupe_array([1, 2, 1, 3, 2])
    assert res == {"result": [1, 2, 3], "original_count": 5, "unique_count": 3, "removed_count": 2}

    objs = dedupe_array([{"a": 1, "b": 2}, {"b": 2, "a": 1}, {"a": 3}])
    assert objs["unique_count"] == 2
    assert objs["removed_count"] == 1


def test_dedupe_by_key() -> None:
    items = [{"id": 1, "v": "a"}, {"id": 2, "v": "b"}, {"id": 1, "v": "dup"}]
    res = dedupe_array(items, key="id")
    assert res == {
        "result": [{"id": 1, "v": "a"}, {"id": 2, "v": "b"}],
        "original_count": 3,
        "unique_count": 2,
        "removed_count": 1,
    }


def test_api_health_index_and_dedupe() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "JSON Array Dedupe" in idx.text

    ok = client.post(
        "/dedupe",
        json={"items": [{"id": 1}, {"id": 1}, {"id": 2}], "key": "id"},
    )
    assert ok.status_code == 200
    assert ok.json()["unique_count"] == 2

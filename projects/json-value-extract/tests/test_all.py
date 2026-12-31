from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from jvalext.api import app
from jvalext.core import extract_values

client = TestClient(app)


def test_extract_nested_values() -> None:
    data = {"a": [{"id": 1}, {"id": 2, "nested": {"id": 3}}], "id": 0}
    res = extract_values(data, "id")
    assert res == {"key": "id", "count": 4, "values": [1, 2, 3, 0]}


def test_empty_key_raises_value_error() -> None:
    with pytest.raises(ValueError):
        extract_values({"a": 1}, "   ")


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "JSON Value Extract" in idx.text

    ok = client.post("/extract", json={"data": {"x": [{"k": "v1"}, {"k": "v2"}]}, "key": "k"})
    assert ok.status_code == 200
    assert ok.json() == {"key": "k", "count": 2, "values": ["v1", "v2"]}

    bad = client.post("/extract", json={"data": {}, "key": ""})
    assert bad.status_code == 400

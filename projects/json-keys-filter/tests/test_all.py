from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from jkeyfilt.api import app
from jkeyfilt.core import filter_keys

client = TestClient(app)


def test_include_and_exclude() -> None:
    data = {"a": 1, "b": 2, "c": 3}
    inc = filter_keys(data, ["a", "c"], mode="include")
    assert inc == {"result": {"a": 1, "c": 3}, "kept": 2, "removed": 1}

    exc = filter_keys(data, ["b"], mode="exclude")
    assert exc == {"result": {"a": 1, "c": 3}, "kept": 2, "removed": 1}


def test_invalid_mode_raises_value_error() -> None:
    with pytest.raises(ValueError):
        filter_keys({"a": 1}, ["a"], mode="drop")


def test_api_health_index_and_filter() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "JSON Keys Filter" in idx.text

    ok = client.post("/filter", json={"data": {"x": 1, "y": 2}, "keys": ["x"], "mode": "include"})
    assert ok.status_code == 200
    assert ok.json() == {"result": {"x": 1}, "kept": 1, "removed": 1}

    bad = client.post("/filter", json={"data": {"x": 1}, "keys": ["x"], "mode": "invalid"})
    assert bad.status_code == 400

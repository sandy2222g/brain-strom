from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from jtypesum.api import app
from jtypesum.core import summarize_types

client = TestClient(app)


def test_nested_objects_arrays_bool_int_float_null() -> None:
    raw = '{"a": 1, "b": true, "c": 2.5, "d": null, "e": ["x", {"y": false}]}'
    res = summarize_types(raw)
    assert res["root_type"] == "object"
    assert res["max_depth"] == 4
    assert res["total_nodes"] == 9
    assert res["counts"] == {
        "object": 2,
        "array": 1,
        "string": 1,
        "integer": 1,
        "float": 1,
        "boolean": 2,
        "null": 1,
    }


def test_invalid_json_raises_value_error() -> None:
    with pytest.raises(ValueError):
        summarize_types("")
    with pytest.raises(ValueError):
        summarize_types("{bad json}")


def test_api_health_index_and_summarize() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "JSON Type Summary" in idx.text

    ok = client.post("/summarize", json={"raw_json": "[1, true, null]"})
    assert ok.status_code == 200
    data = ok.json()
    assert data["root_type"] == "array"
    assert data["counts"]["boolean"] == 1
    assert data["counts"]["integer"] == 1
    assert data["counts"]["null"] == 1

    bad = client.post("/summarize", json={"raw_json": "{nope"})
    assert bad.status_code == 400

import pytest
from fastapi.testclient import TestClient
from jsonflat.api import app
from jsonflat.core import flatten_json, unflatten_json

client = TestClient(app)


def test_flatten_nested_lists_and_empty_containers():
    data = {"a": {"b": [1, 2]}, "empty_d": {}, "empty_l": []}
    assert flatten_json(data) == {
        "a.b.0": 1,
        "a.b.1": 2,
        "empty_d": {},
        "empty_l": [],
    }


def test_custom_separator_and_roundtrip():
    nested = {"user": {"name": "Ada", "age": 36}}
    flat = flatten_json(nested, separator="__")
    assert flat == {"user__name": "Ada", "user__age": 36}
    assert unflatten_json(flat, separator="__") == nested


def test_invalid_inputs():
    with pytest.raises(ValueError):
        flatten_json({"a": 1}, separator="")
    with pytest.raises(ValueError):
        unflatten_json({"a": 1}, separator="")
    with pytest.raises(TypeError):
        unflatten_json(["not", "a", "dict"])  # type: ignore[arg-type]


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    f = client.post("/flatten", json={"data": {"x": {"y": 1}}, "separator": "."})
    assert f.status_code == 200
    assert f.json() == {"result": {"x.y": 1}, "key_count": 1}

    u = client.post("/unflatten", json={"data": {"x.y": 1}, "separator": "."})
    assert u.status_code == 200
    assert u.json() == {"result": {"x": {"y": 1}}}

    assert client.post("/flatten", json={"data": {"a": 1}, "separator": ""}).status_code == 400

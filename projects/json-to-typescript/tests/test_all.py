import pytest
from fastapi.testclient import TestClient
from json2ts.api import app
from json2ts.core import generate_ts

client = TestClient(app)


def test_generate_ts_primitives_arrays_and_nested():
    raw = '{"id": 1, "name": "Ada", "active": true, "empty": null, "tags": ["a"], "meta": {"ok": false}}'
    res = generate_ts(raw, root_name="User")
    assert res["root_name"] == "User"
    assert res["interface_count"] == 2
    assert "export interface User" in res["typescript"]
    assert "id: number;" in res["typescript"]
    assert "name: string;" in res["typescript"]
    assert "active: boolean;" in res["typescript"]
    assert "tags: string[];" in res["typescript"]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        generate_ts("   ")
    with pytest.raises(ValueError):
        generate_ts("{bad}")
    with pytest.raises(ValueError):
        generate_ts("{}", root_name="123bad")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"raw_json": '{"x": 1}', "root_name": "Item"})
    assert ok.status_code == 200
    assert "export interface Item" in ok.json()["typescript"]

    assert client.post("/convert", json={"raw_json": "bad"}).status_code == 400

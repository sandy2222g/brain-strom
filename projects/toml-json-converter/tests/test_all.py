import json

import pytest
from fastapi.testclient import TestClient
from tomljson.api import app
from tomljson.core import convert_toml_to_json

client = TestClient(app)


def test_convert_nested_and_date():
    toml_text = """
[app]
name = "demo"
ports = [8000, 8080]
released = 2026-12-24
"""
    res = convert_toml_to_json(toml_text, indent=2)
    assert res["top_level_keys"] == ["app"]
    assert res["key_count"] == 4
    parsed = json.loads(res["json"])
    assert parsed["app"]["released"] == "2026-12-24"
    assert parsed["app"]["ports"] == [8000, 8080]


def test_convert_invalid_inputs():
    with pytest.raises(ValueError):
        convert_toml_to_json("   ")
    with pytest.raises(ValueError):
        convert_toml_to_json("a = [1, 2")
    with pytest.raises(ValueError):
        convert_toml_to_json("a = 1", indent=9)
    with pytest.raises(ValueError):
        convert_toml_to_json("a = 1", indent=-1)


def test_api_health_index_and_convert():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"toml_text": "x = 1", "indent": 0})
    assert ok.status_code == 200
    assert ok.json()["json"] == '{"x": 1}'

    bad = client.post("/convert", json={"toml_text": "broken ="})
    assert bad.status_code == 400

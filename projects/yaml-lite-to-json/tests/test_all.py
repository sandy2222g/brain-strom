import pytest
from fastapi.testclient import TestClient
from yamllite.api import app
from yamllite.core import yaml_to_json

client = TestClient(app)


def test_yaml_nested_lists_and_scalars():
    sample = (
        "# comment\n"
        'name: "demo"\n'
        "enabled: true\n"
        "empty: null\n"
        "count: 4\n"
        "ratio: 1.25\n"
        "inline: [a, b]\n"
        "nested:\n"
        "  host: localhost\n"
        "items:\n"
        "  - one\n"
        "  - two\n"
    )
    res = yaml_to_json(sample, indent=2)
    assert res["top_level_type"] == "dict"
    assert res["data"] == {
        "name": "demo",
        "enabled": True,
        "empty": None,
        "count": 4,
        "ratio": 1.25,
        "inline": ["a", "b"],
        "nested": {"host": "localhost"},
        "items": ["one", "two"],
    }


def test_invalid_inputs():
    with pytest.raises(ValueError):
        yaml_to_json("   # only comment\n")
    with pytest.raises(ValueError):
        yaml_to_json("no colon here")
    with pytest.raises(ValueError):
        yaml_to_json("a: 1", indent=9)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/convert", json={"yaml_text": "k: v", "indent": 0})
    assert ok.status_code == 200
    assert ok.json()["json"] == '{"k": "v"}'

    assert client.post("/convert", json={"yaml_text": ""}).status_code == 400

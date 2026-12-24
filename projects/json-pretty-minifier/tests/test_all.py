import pytest
from fastapi.testclient import TestClient
from jsonfmt.api import app
from jsonfmt.core import format_json

client = TestClient(app)


def test_pretty_minify_and_sort_keys():
    raw = '{"b": 1, "a": 2}'
    pretty = format_json(raw, mode="pretty", indent=2, sort_keys=True)
    assert pretty["top_level_type"] == "dict"
    assert pretty["output"] == '{\n  "a": 2,\n  "b": 1\n}'

    mini = format_json(pretty["output"], mode="minify", sort_keys=True)
    assert mini["output"] == '{"a":2,"b":1}'
    assert mini["output_bytes"] < pretty["output_bytes"]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        format_json("   ")
    with pytest.raises(ValueError):
        format_json("{bad}")
    with pytest.raises(ValueError):
        format_json("{}", mode="yaml")
    with pytest.raises(ValueError):
        format_json("{}", indent=9)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/format", json={"raw_text": '{"b":1,"a":2}', "mode": "minify", "sort_keys": True})
    assert ok.status_code == 200
    assert ok.json()["output"] == '{"a":2,"b":1}'

    assert client.post("/format", json={"raw_text": "bad"}).status_code == 400

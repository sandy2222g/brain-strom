import json

from fastapi.testclient import TestClient
from jsonlview.api import app
from jsonlview.core import parse_jsonl

client = TestClient(app)


def test_parse_jsonl_valid_blank_and_errors():
    raw = '{"id": 1, "a": true}\n\n{bad}\n{"id": 2, "b": "hi"}\n'
    res = parse_jsonl(raw)
    assert res["valid_count"] == 2
    assert res["error_count"] == 1
    assert res["errors"][0]["line"] == 3
    assert res["keys"] == ["a", "b", "id"]
    assert len(json.loads(res["json_array"])) == 2


def test_parse_jsonl_empty():
    res = parse_jsonl("   \n ")
    assert res["valid_count"] == 0
    assert res["error_count"] == 0
    assert res["json_array"] == "[]"


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/parse", json={"raw_text": '{"x": 1}\n{"x": 2}'})
    assert res.status_code == 200
    assert res.json()["valid_count"] == 2

import json

from fastapi.testclient import TestClient

from hdr2json.api import app
from hdr2json.core import headers_to_json

client = TestClient(app)


def test_headers_to_json() -> None:
    raw = "Host: example.com\nSet-Cookie: a=1\nset-cookie: b=2"
    res = headers_to_json(raw, lowercase_keys=True)
    assert res["headers"] == {"host": "example.com", "set-cookie": ["a=1", "b=2"]}
    assert json.loads(res["json"]) == res["headers"]
    assert res["count"] == 3


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Headers to JSON" in client.get("/").text
    ok = client.post("/convert", json={"raw_headers": "Host: example.com", "lowercase_keys": False})
    assert ok.status_code == 200
    assert ok.json()["headers"] == {"Host": "example.com"}

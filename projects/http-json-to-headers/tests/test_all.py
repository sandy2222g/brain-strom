import pytest
from fastapi.testclient import TestClient

from json2hdr.api import app
from json2hdr.core import json_to_headers

client = TestClient(app)


def test_json_to_headers() -> None:
    res = json_to_headers({"Host": "example.com", "Set-Cookie": ["a=1", "b=2"]})
    assert res == {
        "raw": "Host: example.com\nSet-Cookie: a=1\nSet-Cookie: b=2",
        "line_count": 3,
    }


def test_json_to_headers_validation() -> None:
    with pytest.raises(ValueError, match="must not be empty"):
        json_to_headers({})


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "JSON to HTTP Headers" in client.get("/").text
    ok = client.post("/convert", json={"headers": {"Accept": "*/*"}})
    assert ok.status_code == 200
    assert ok.json() == {"raw": "Accept: */*", "line_count": 1}

    bad = client.post("/convert", json={"headers": {}})
    assert bad.status_code == 400

import pytest
from fastapi.testclient import TestClient
from origparse.api import app
from origparse.core import parse_origin

client = TestClient(app)


def test_parse_origin_cases() -> None:
    res = parse_origin("Origin: https://App.Example.com:8443")
    assert res == {
        "origin": "https://app.example.com:8443",
        "is_null": False,
        "scheme": "https",
        "host": "app.example.com",
        "port": 8443,
    }

    null_res = parse_origin("null")
    assert null_res == {
        "origin": "null",
        "is_null": True,
        "scheme": None,
        "host": None,
        "port": None,
    }


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_origin("   ")
    with pytest.raises(ValueError, match="Invalid Origin"):
        parse_origin("example.com")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Origin Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "https://a.test"})
    assert ok_res.status_code == 200
    assert ok_res.json()["host"] == "a.test"

    bad_res = client.post("/parse", json={"header": "bad"})
    assert bad_res.status_code == 400

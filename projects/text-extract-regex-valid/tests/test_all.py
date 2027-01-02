"""Tests for text-extract-regex-valid."""

from fastapi.testclient import TestClient

from rxvalid import validate_regex
from rxvalid.api import app


def test_validate_regex() -> None:
    assert validate_regex(r"(?P<k>\w+)=(\d+)") == {
        "valid": True,
        "error": None,
        "groups": 2,
        "groupindex": {"k": 1},
    }
    bad = validate_regex("[unclosed")
    assert bad["valid"] is False
    assert bad["error"] is not None
    assert bad["groups"] == 0
    assert bad["groupindex"] == {}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/validate", json={"pattern": r"(?P<id>\d+)"})
    assert resp.status_code == 200
    assert resp.json() == {
        "valid": True,
        "error": None,
        "groups": 1,
        "groupindex": {"id": 1},
    }

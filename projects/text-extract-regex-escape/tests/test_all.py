"""Tests for text-extract-regex-escape."""

from fastapi.testclient import TestClient

from rxesc import escape_regex
from rxesc.api import app


def test_escape_regex() -> None:
    assert escape_regex("a.b+c?") == {
        "escaped": r"a\.b\+c\?",
        "original_length": 6,
        "escaped_length": 9,
    }
    assert escape_regex("plain") == {
        "escaped": "plain",
        "original_length": 5,
        "escaped_length": 5,
    }


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/escape", json={"text": "1.0 (beta)"})
    assert resp.status_code == 200
    assert resp.json()["escaped"] == r"1\.0\ \(beta\)"

from __future__ import annotations

from fastapi.testclient import TestClient

from charcnt.api import app
from charcnt.core import count_chars

client = TestClient(app)


def test_empty_string() -> None:
    assert count_chars("") == {
        "total": 0,
        "no_spaces": 0,
        "letters": 0,
        "digits": 0,
        "whitespace": 0,
        "punctuation": 0,
        "uppercase": 0,
        "lowercase": 0,
        "ascii": 0,
        "non_ascii": 0,
        "lines": 0,
        "utf8_bytes": 0,
    }


def test_mixed_ascii() -> None:
    res = count_chars("Hi, 42!\n")
    assert res["total"] == 8
    assert res["no_spaces"] == 6
    assert res["letters"] == 2
    assert res["digits"] == 2
    assert res["whitespace"] == 2
    assert res["punctuation"] == 2
    assert res["uppercase"] == 1
    assert res["lowercase"] == 1
    assert res["ascii"] == 8
    assert res["non_ascii"] == 0
    assert res["lines"] == 1
    assert res["utf8_bytes"] == 8


def test_unicode_utf8_bytes() -> None:
    res = count_chars("é")
    assert res["total"] == 1
    assert res["non_ascii"] == 1
    assert res["utf8_bytes"] == 2


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Character Counter" in idx.text

    res = client.post("/count", json={"text": "Ab 1!"})
    assert res.status_code == 200
    data = res.json()
    assert data["total"] == 5
    assert data["digits"] == 1

"""Tests for text-extract-regex-matches."""

import pytest
from fastapi.testclient import TestClient

from rxmatch import extract_matches
from rxmatch.api import app


def test_extract_matches() -> None:
    assert extract_matches("a1 b22 c333", r"\d+") == {
        "matches": ["1", "22", "333"],
        "count": 3,
    }
    assert extract_matches("Foo foo BAR", r"foo", ignore_case=True) == {
        "matches": ["Foo", "foo"],
        "count": 2,
    }
    with pytest.raises(ValueError, match="empty"):
        extract_matches("abc", "")
    with pytest.raises(ValueError, match="invalid regex"):
        extract_matches("abc", "[unclosed")


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post(
        "/extract",
        json={"text": "Cat dog CAT", "pattern": "cat", "ignore_case": True},
    )
    assert resp.status_code == 200
    assert resp.json() == {"matches": ["Cat", "CAT"], "count": 2}
    bad = client.post("/extract", json={"text": "abc", "pattern": "["})
    assert bad.status_code == 400

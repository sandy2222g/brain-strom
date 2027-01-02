"""Tests for text-extract-regex-groups."""

import pytest
from fastapi.testclient import TestClient

from rxgroups import extract_groups
from rxgroups.api import app


def test_extract_groups() -> None:
    result = extract_groups("a=1 b=2", r"(?P<k>\w+)=(?P<v>\d+)")
    assert result == {
        "matches": [
            {"full": "a=1", "groups": ["a", "1"], "named": {"k": "a", "v": "1"}},
            {"full": "b=2", "groups": ["b", "2"], "named": {"k": "b", "v": "2"}},
        ],
        "count": 2,
    }
    with pytest.raises(ValueError, match="empty"):
        extract_groups("abc", "")
    with pytest.raises(ValueError, match="invalid regex"):
        extract_groups("abc", "[")


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post(
        "/extract",
        json={"text": "id:42", "pattern": r"(\w+):(?P<num>\d+)"},
    )
    assert resp.status_code == 200
    assert resp.json() == {
        "matches": [{"full": "id:42", "groups": ["id", "42"], "named": {"num": "42"}}],
        "count": 1,
    }
    bad = client.post("/extract", json={"text": "abc", "pattern": "["})
    assert bad.status_code == 400

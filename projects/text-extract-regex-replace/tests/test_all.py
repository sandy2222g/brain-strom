"""Tests for text-extract-regex-replace."""

import pytest
from fastapi.testclient import TestClient

from rxrepl import regex_replace
from rxrepl.api import app


def test_regex_replace() -> None:
    assert regex_replace("a1 b22 c", r"\d+", "#") == {
        "output": "a# b# c",
        "replacements": 2,
    }
    assert regex_replace("Foo foo BAR", r"foo", "baz", ignore_case=True) == {
        "output": "baz baz BAR",
        "replacements": 2,
    }
    with pytest.raises(ValueError, match="empty"):
        regex_replace("abc", "")
    with pytest.raises(ValueError, match="invalid regex"):
        regex_replace("abc", "[")


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post(
        "/replace",
        json={"text": "x1y2", "pattern": r"\d", "replacement": "0"},
    )
    assert resp.status_code == 200
    assert resp.json() == {"output": "x0y0", "replacements": 2}
    bad = client.post("/replace", json={"text": "abc", "pattern": "["})
    assert bad.status_code == 400

"""Tests for text-extract-regex-split."""

import pytest
from fastapi.testclient import TestClient

from rxsplit import regex_split
from rxsplit.api import app


def test_regex_split() -> None:
    assert regex_split("a, b,c", r",\s*") == {"parts": ["a", "b", "c"], "count": 3}
    assert regex_split("a,b,c", r",", maxsplit=1) == {"parts": ["a", "b,c"], "count": 2}
    with pytest.raises(ValueError, match="empty"):
        regex_split("a,b", "")
    with pytest.raises(ValueError, match="maxsplit"):
        regex_split("a,b", r",", maxsplit=-1)
    with pytest.raises(ValueError, match="invalid regex"):
        regex_split("a,b", r"[")


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/split", json={"text": "x|y|z", "pattern": r"\|", "maxsplit": 1})
    assert resp.status_code == 200
    assert resp.json() == {"parts": ["x", "y|z"], "count": 2}
    bad = client.post("/split", json={"text": "x", "pattern": ""})
    assert bad.status_code == 400

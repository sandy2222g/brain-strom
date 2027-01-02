"""Tests for text-extract-fnmatch-filter."""

import pytest
from fastapi.testclient import TestClient

from fnmfilt import filter_globs
from fnmfilt.api import app


def test_filter_globs() -> None:
    lines = ["a.py", "b.log", "c.py"]
    assert filter_globs(lines, "*.py") == {"items": ["a.py", "c.py"], "count": 2}
    assert filter_globs(lines, "*.py", invert=True) == {"items": ["b.log"], "count": 1}
    with pytest.raises(ValueError, match="empty"):
        filter_globs(lines, "")


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post(
        "/filter",
        json={"lines": ["a.py", "b.log"], "pattern": "*.log", "invert": True},
    )
    assert resp.status_code == 200
    assert resp.json() == {"items": ["a.py"], "count": 1}
    assert client.post("/filter", json={"lines": ["a"], "pattern": ""}).status_code == 400

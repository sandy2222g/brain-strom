"""Tests for text-extract-glob-match."""

import pytest
from fastapi.testclient import TestClient

from globmatch import match_globs
from globmatch.api import app


def test_match_globs() -> None:
    assert match_globs(["a.py", "b.txt", "c.py"], "*.py") == {
        "matched": ["a.py", "c.py"],
        "count": 2,
    }
    with pytest.raises(ValueError, match="empty"):
        match_globs(["a.py"], "")


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/match", json={"lines": ["a.md", "b.py"], "pattern": "*.md"})
    assert resp.status_code == 200
    assert resp.json() == {"matched": ["a.md"], "count": 1}
    bad = client.post("/match", json={"lines": ["a.md"], "pattern": ""})
    assert bad.status_code == 400

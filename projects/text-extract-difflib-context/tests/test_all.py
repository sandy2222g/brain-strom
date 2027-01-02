"""Tests for text-extract-difflib-context."""

import pytest
from fastapi.testclient import TestClient

from diffctx import context_diff
from diffctx.api import app


def test_context_diff() -> None:
    same = context_diff("a\nb", "a\nb")
    assert same == {"diff": "", "has_changes": False, "lines": 0}
    changed = context_diff("a\nb", "a\nc", n=1)
    assert changed["has_changes"] is True
    assert "! b" in str(changed["diff"])
    assert "! c" in str(changed["diff"])
    with pytest.raises(ValueError, match="n must be >= 0"):
        context_diff("a", "b", n=-1)


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/diff", json={"left": "x", "right": "y", "n": 0})
    assert resp.status_code == 200
    assert resp.json()["has_changes"] is True
    assert client.post("/diff", json={"left": "x", "right": "y", "n": -1}).status_code == 400

"""Tests for text-extract-difflib-close."""

import pytest
from fastapi.testclient import TestClient

from diffclose import close_matches
from diffclose.api import app


def test_close_matches() -> None:
    res = close_matches("appel", ["ape", "apple", "peach", "puppy"])
    assert res == {"matches": ["apple", "ape"], "count": 2}
    with pytest.raises(ValueError, match="empty"):
        close_matches("", ["a"])
    with pytest.raises(ValueError, match="cutoff"):
        close_matches("a", ["a"], cutoff=1.5)


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post(
        "/match",
        json={"word": "appel", "candidates": ["apple", "banana"], "n": 1, "cutoff": 0.6},
    )
    assert resp.status_code == 200
    assert resp.json() == {"matches": ["apple"], "count": 1}
    assert client.post("/match", json={"word": "", "candidates": ["a"]}).status_code == 400

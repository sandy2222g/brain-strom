"""Tests for text-extract-textwrap-shorten."""

import pytest
from fastapi.testclient import TestClient

from twshort import shorten_text
from twshort.api import app


def test_shorten_text() -> None:
    assert shorten_text("hello world", width=20) == {
        "output": "hello world",
        "truncated": False,
        "length": 11,
    }
    res = shorten_text("hello world from python", width=15, placeholder="...")
    assert res == {"output": "hello world...", "truncated": True, "length": 14}
    with pytest.raises(ValueError, match="width"):
        shorten_text("hello", width=2, placeholder="...")


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post(
        "/shorten",
        json={"text": "one two three four", "width": 12, "placeholder": "..."},
    )
    assert resp.status_code == 200
    assert resp.json()["truncated"] is True
    assert client.post("/shorten", json={"text": "hi", "width": 1}).status_code == 400

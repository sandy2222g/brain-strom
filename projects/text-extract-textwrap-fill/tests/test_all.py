"""Tests for text-extract-textwrap-fill."""

import pytest
from fastapi.testclient import TestClient

from twfill import fill_text
from twfill.api import app


def test_fill_text() -> None:
    res = fill_text("one two three four five six", width=12)
    assert res["width"] == 12
    assert res["lines"] == 3
    with pytest.raises(ValueError, match="between 10 and 500"):
        fill_text("hello", width=5)
    with pytest.raises(ValueError, match="between 10 and 500"):
        fill_text("hello", width=501)


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/fill", json={"text": "alpha beta gamma delta", "width": 12})
    assert resp.status_code == 200
    assert resp.json()["width"] == 12
    assert client.post("/fill", json={"text": "hi", "width": 5}).status_code == 400

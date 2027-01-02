"""Tests for text-extract-textwrap-wrap."""

import pytest
from fastapi.testclient import TestClient

from twwrap import wrap_to_list
from twwrap.api import app


def test_wrap_to_list() -> None:
    res = wrap_to_list("one two three four five six", width=12)
    assert res["count"] == 3
    assert len(res["lines"]) == 3
    with pytest.raises(ValueError, match="between 10 and 500"):
        wrap_to_list("hi", width=5)
    with pytest.raises(ValueError, match="between 10 and 500"):
        wrap_to_list("hi", width=501)


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/wrap", json={"text": "alpha beta gamma delta", "width": 12})
    assert resp.status_code == 200
    assert resp.json()["count"] >= 2
    assert client.post("/wrap", json={"text": "hi", "width": 5}).status_code == 400

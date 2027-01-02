"""Tests for text-extract-unicode-blocks."""

from fastapi.testclient import TestClient

from unicat import unicode_categories
from unicat.api import app


def test_unicode_categories() -> None:
    assert unicode_categories("") == {"total": 0, "categories": {}}
    assert unicode_categories("Aa1 !") == {
        "total": 5,
        "categories": {"Ll": 1, "Lu": 1, "Nd": 1, "Po": 1, "Zs": 1},
    }


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/analyze", json={"text": "Ab1"})
    assert resp.status_code == 200
    assert resp.json() == {"total": 3, "categories": {"Ll": 1, "Lu": 1, "Nd": 1}}

"""Tests for text-extract-textwrap-dedent."""

from fastapi.testclient import TestClient

from twdedent import dedent_text
from twdedent.api import app


def test_dedent_text() -> None:
    assert dedent_text("    a\n    b") == {"output": "a\nb", "removed_chars": 8}
    assert dedent_text("plain") == {"output": "plain", "removed_chars": 0}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/dedent", json={"text": "  x\n  y"})
    assert resp.status_code == 200
    assert resp.json() == {"output": "x\ny", "removed_chars": 4}

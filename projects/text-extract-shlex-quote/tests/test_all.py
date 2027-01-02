"""Tests for text-extract-shlex-quote."""

from fastapi.testclient import TestClient

from shxquote import quote_shell
from shxquote.api import app


def test_quote_shell() -> None:
    assert quote_shell("hello") == {"quoted": "hello", "changed": False}
    assert quote_shell("hello world") == {"quoted": "'hello world'", "changed": True}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/quote", json={"text": "a b"})
    assert resp.status_code == 200
    assert resp.json() == {"quoted": "'a b'", "changed": True}

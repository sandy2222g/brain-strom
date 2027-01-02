"""Tests for text-extract-url-unquote."""

from fastapi.testclient import TestClient

from urlunquote import unquote_url_part
from urlunquote.api import app


def test_unquote_url_part() -> None:
    assert unquote_url_part("a%20b%2Fc") == {"decoded": "a b/c", "changed": True}
    assert unquote_url_part("a+b%20c", plus=True) == {"decoded": "a b c", "changed": True}
    assert unquote_url_part("plain") == {"decoded": "plain", "changed": False}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/unquote", json={"text": "x+y", "plus": True})
    assert resp.status_code == 200
    assert resp.json() == {"decoded": "x y", "changed": True}

"""Tests for text-extract-url-quote."""

from fastapi.testclient import TestClient

from urlquote import quote_url_part
from urlquote.api import app


def test_quote_url_part() -> None:
    assert quote_url_part("a b/c") == {"encoded": "a%20b%2Fc", "changed": True}
    assert quote_url_part("a b/c", safe="/") == {"encoded": "a%20b/c", "changed": True}
    assert quote_url_part("plain") == {"encoded": "plain", "changed": False}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/quote", json={"text": "x y", "safe": ""})
    assert resp.status_code == 200
    assert resp.json() == {"encoded": "x%20y", "changed": True}

"""Tests for text-extract-html-unescape."""

from fastapi.testclient import TestClient

from htmlunesc import unescape_html
from htmlunesc.api import app


def test_unescape_html() -> None:
    assert unescape_html("&lt;b&gt;&quot;hi&quot;&lt;/b&gt;") == {
        "unescaped": '<b>"hi"</b>',
        "changed": True,
    }
    assert unescape_html("plain") == {"unescaped": "plain", "changed": False}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/unescape", json={"text": "a &amp; b"})
    assert resp.status_code == 200
    assert resp.json() == {"unescaped": "a & b", "changed": True}

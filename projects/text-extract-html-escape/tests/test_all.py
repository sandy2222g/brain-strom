"""Tests for text-extract-html-escape."""

from fastapi.testclient import TestClient

from htmlesc import escape_html
from htmlesc.api import app


def test_escape_html() -> None:
    assert escape_html('<b>"hi"</b>') == {
        "escaped": "&lt;b&gt;&quot;hi&quot;&lt;/b&gt;",
        "changed": True,
    }
    assert escape_html('<b>"hi"</b>', quote=False) == {
        "escaped": '&lt;b&gt;"hi"&lt;/b&gt;',
        "changed": True,
    }
    assert escape_html("plain") == {"escaped": "plain", "changed": False}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/escape", json={"text": "a & b", "quote": True})
    assert resp.status_code == 200
    assert resp.json() == {"escaped": "a &amp; b", "changed": True}

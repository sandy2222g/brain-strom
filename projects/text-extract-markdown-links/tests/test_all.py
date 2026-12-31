from __future__ import annotations

from fastapi.testclient import TestClient

from extmdlinks.api import app
from extmdlinks.core import extract_md_links

client = TestClient(app)


def test_extract_md_links_excludes_images() -> None:
    md = "See [Docs](https://example.com) and ![Logo](./logo.png) and [Home](/)."
    res = extract_md_links(md)
    assert res == {
        "links": [
            {"label": "Docs", "url": "https://example.com"},
            {"label": "Home", "url": "/"},
        ],
        "count": 2,
    }


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Markdown Links" in idx.text

    ok = client.post("/extract", json={"text": "[A](https://a.test)"})
    assert ok.status_code == 200
    assert ok.json() == {"links": [{"label": "A", "url": "https://a.test"}], "count": 1}

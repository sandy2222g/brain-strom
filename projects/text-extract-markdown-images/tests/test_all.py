from __future__ import annotations

from fastapi.testclient import TestClient

from extmdimgs.api import app
from extmdimgs.core import extract_md_images

client = TestClient(app)


def test_extract_md_images_only() -> None:
    md = "![Logo](./logo.png) and [Link](https://example.com) and ![](https://a.test/x.png)"
    res = extract_md_images(md)
    assert res == {
        "images": [
            {"alt": "Logo", "url": "./logo.png"},
            {"alt": "", "url": "https://a.test/x.png"},
        ],
        "count": 2,
    }


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Markdown Images" in idx.text

    ok = client.post("/extract", json={"text": "![Pic](https://a.test/p.png)"})
    assert ok.status_code == 200
    assert ok.json() == {"images": [{"alt": "Pic", "url": "https://a.test/p.png"}], "count": 1}

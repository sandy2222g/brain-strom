from __future__ import annotations

from fastapi.testclient import TestClient

from mdstriplinks.api import app
from mdstriplinks.core import strip_links

client = TestClient(app)


def test_strip_links_and_images() -> None:
    md = "See [docs](https://example.com) and ![logo](./logo.png)."
    res = strip_links(md, keep_images=False)
    assert res == {
        "output": "See docs and logo.",
        "links_removed": 1,
        "images_removed": 1,
    }


def test_keep_images() -> None:
    md = "See [docs](https://example.com) and ![logo](./logo.png)."
    res = strip_links(md, keep_images=True)
    assert res == {
        "output": "See docs and ![logo](./logo.png).",
        "links_removed": 1,
        "images_removed": 0,
    }


def test_empty_input() -> None:
    assert strip_links("") == {"output": "", "links_removed": 0, "images_removed": 0}


def test_api_health_index_and_strip() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Markdown Strip Links" in idx.text

    res = client.post(
        "/strip",
        json={"markdown_text": "[hi](https://a.test)", "keep_images": False},
    )
    assert res.status_code == 200
    assert res.json() == {"output": "hi", "links_removed": 1, "images_removed": 0}

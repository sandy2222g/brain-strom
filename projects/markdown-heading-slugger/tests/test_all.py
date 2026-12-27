from __future__ import annotations

from fastapi.testclient import TestClient

from mdslugger.api import app
from mdslugger.core import slugify_headings

client = TestClient(app)


def test_slugify_headings_and_duplicates() -> None:
    text = "# Getting Started\n## Install & Setup!\n## Examples\n## Examples\nExamples\n"
    res = slugify_headings(text)
    assert res["count"] == 5
    assert res["items"] == [
        {"heading": "Getting Started", "slug": "getting-started", "anchor": "#getting-started"},
        {"heading": "Install & Setup!", "slug": "install-setup", "anchor": "#install-setup"},
        {"heading": "Examples", "slug": "examples", "anchor": "#examples"},
        {"heading": "Examples", "slug": "examples-1", "anchor": "#examples-1"},
        {"heading": "Examples", "slug": "examples-2", "anchor": "#examples-2"},
    ]


def test_empty_input() -> None:
    assert slugify_headings("") == {"items": [], "count": 0}
    assert slugify_headings("   \n\n  ") == {"items": [], "count": 0}


def test_api_health_index_and_slugify() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Markdown Heading Slugger" in idx.text

    res = client.post("/slugify", json={"text": "## Hello, World!"})
    assert res.status_code == 200
    assert res.json() == {
        "items": [{"heading": "Hello, World!", "slug": "hello-world", "anchor": "#hello-world"}],
        "count": 1,
    }

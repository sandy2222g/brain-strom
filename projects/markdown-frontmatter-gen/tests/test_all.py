import pytest
from fastapi.testclient import TestClient
from mdfmgen.api import app
from mdfmgen.core import generate_frontmatter

client = TestClient(app)


def test_generate_minimal_and_full():
    minimal = generate_frontmatter("Hello World")
    assert minimal["frontmatter"] == "---\ntitle: Hello World\ndraft: false\n---"
    assert minimal["tag_count"] == 0

    full = generate_frontmatter(
        "Guide: v1",
        date="2026-12-25",
        author="Ada",
        tags=["python", "api"],
        draft=True,
        description="Note #1",
    )
    assert 'title: "Guide: v1"' in full["frontmatter"]
    assert "tags: [python, api]" in full["frontmatter"]
    assert "draft: true" in full["frontmatter"]
    assert 'description: "Note #1"' in full["frontmatter"]
    assert full["tag_count"] == 2


def test_empty_title_raises():
    with pytest.raises(ValueError):
        generate_frontmatter("   ")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/generate", json={"title": "Demo", "tags": ["a", "b"]})
    assert ok.status_code == 200
    assert ok.json()["tag_count"] == 2

    assert client.post("/generate", json={"title": ""}).status_code == 400

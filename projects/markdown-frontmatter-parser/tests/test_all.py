import pytest
from fastapi.testclient import TestClient
from mdfront.api import app
from mdfront.core import parse_frontmatter

client = TestClient(app)


def test_parse_frontmatter_types_and_body():
    doc = (
        "---\n"
        'title: "Hello"\n'
        "draft: false\n"
        "count: 3\n"
        "ratio: 1.5\n"
        "tags: [a, b, c]\n"
        "---\n"
        "# Body\n"
        "Line two"
    )
    res = parse_frontmatter(doc)
    assert res["has_frontmatter"] is True
    assert res["metadata"] == {
        "title": "Hello",
        "draft": False,
        "count": 3,
        "ratio": 1.5,
        "tags": ["a", "b", "c"],
    }
    assert res["body"] == "# Body\nLine two"


def test_plain_markdown_and_unclosed_error():
    plain = parse_frontmatter("# Just a heading")
    assert plain["has_frontmatter"] is False
    assert plain["metadata"] == {}

    with pytest.raises(ValueError):
        parse_frontmatter("---\ntitle: unclosed\n")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/parse", json={"text": "---\ntitle: Hi\n---\nBody"})
    assert ok.status_code == 200
    assert ok.json()["metadata"] == {"title": "Hi"}

    assert client.post("/parse", json={"text": "---\ntitle: broken"}).status_code == 400

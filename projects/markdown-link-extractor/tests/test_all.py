from fastapi.testclient import TestClient
from mdlinks.api import app
from mdlinks.core import extract_links

client = TestClient(app)


def test_extract_all_kinds_and_duplicates():
    md = (
        "Read [Docs](https://example.com/docs), [Intro](#intro), "
        "[Mail](mailto:a@b.com), [Local](./local.md), "
        "![Logo](https://example.com/logo.png), and https://example.com/docs."
    )
    res = extract_links(md)
    assert res["total"] == 6
    assert len(res["links"]) == 5
    assert len(res["images"]) == 1
    assert res["duplicates"] == ["https://example.com/docs"]
    assert res["counts_by_kind"] == {
        "external": 3,
        "anchor": 1,
        "mailto": 1,
        "relative": 1,
    }


def test_extract_empty():
    res = extract_links("")
    assert res["total"] == 0
    assert res["links"] == []
    assert res["images"] == []


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/extract", json={"markdown_text": "[A](https://a.test)"})
    assert res.status_code == 200
    assert res.json()["total"] == 1

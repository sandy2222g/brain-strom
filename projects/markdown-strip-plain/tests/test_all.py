from fastapi.testclient import TestClient
from mdstrip.api import app
from mdstrip.core import strip_markdown

client = TestClient(app)


def test_strip_markdown_elements() -> None:
    md = (
        "# Hello\n"
        "A **bold** _word_ and ~~gone~~ with `code`.\n"
        "See [docs](https://example.com) and ![logo](logo.png).\n"
        "> Quoted\n"
        "- First\n"
        "2. Second"
    )
    res = strip_markdown(md)
    plain = res["plain_text"]
    assert "Hello" in plain
    assert "bold word and gone with code." in plain
    assert "See docs and logo." in plain
    assert "Quoted" in plain
    assert "First" in plain
    assert "Second" in plain
    assert "**" not in plain
    assert res["plain_chars"] < res["original_chars"]
    assert res["reduction_pct"] > 0

    empty = strip_markdown("")
    assert empty == {
        "plain_text": "",
        "original_chars": 0,
        "plain_chars": 0,
        "reduction_pct": 0.0,
    }


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Markdown Strip Plain" in index_res.text

    res = client.post("/strip", json={"markdown_text": "# Hi **there**"})
    assert res.status_code == 200
    assert res.json()["plain_text"] == "Hi there"

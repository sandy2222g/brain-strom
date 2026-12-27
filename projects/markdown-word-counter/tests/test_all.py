import pytest
from fastapi.testclient import TestClient
from mdwords.api import app
from mdwords.core import count_markdown

client = TestClient(app)


def test_count_markdown_strips_code_and_urls():
    md = (
        "# Title\n"
        "See [docs](https://example.com/a/b/c) and `inline_code`.\n"
        "```python\n"
        "def foo():\n"
        "    return 42\n"
        "```\n"
    )
    res = count_markdown(md, wpm=200)
    assert res["headings"] == 1
    assert res["code_blocks"] == 1
    assert res["prose_words"] == 4  # Title, See, docs, and
    assert res["raw_words"] > res["prose_words"]


def test_invalid_wpm_raises():
    with pytest.raises(ValueError):
        count_markdown("hello", wpm=0)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/count", json={"text": "# Hi\nOne two", "wpm": 100})
    assert ok.status_code == 200
    assert ok.json()["prose_words"] == 3

    assert client.post("/count", json={"text": "hi", "wpm": 0}).status_code == 400

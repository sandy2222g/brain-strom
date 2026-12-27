from fastapi.testclient import TestClient
from mdoutline.api import app
from mdoutline.core import extract_outline

client = TestClient(app)


def test_extract_outline_ignores_code_fences_and_dedupes_anchors():
    md = (
        "# Title\n"
        "## Setup\n"
        "```bash\n"
        "# comment inside code fence\n"
        "```\n"
        "### Setup\n"
    )
    res = extract_outline(md)
    assert res["count"] == 3
    assert [h["anchor"] for h in res["headings"]] == ["title", "setup", "setup-1"]
    assert res["toc_markdown"] == (
        "- [Title](#title)\n"
        "  - [Setup](#setup)\n"
        "    - [Setup](#setup-1)"
    )


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/outline", json={"markdown_text": "# Hello\n## World"})
    assert res.status_code == 200
    assert res.json()["count"] == 2

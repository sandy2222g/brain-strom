from fastapi.testclient import TestClient
from mdslugchk.api import app
from mdslugchk.core import check_anchors

client = TestClient(app)


def test_check_anchors_valid_and_broken():
    md = (
        "# Overview\n"
        "See [Setup](#setup), [Again](#setup-1), and [Bad](#missing).\n"
        "## Setup\n"
        "```md\n# Code\n[X](#code)\n```\n"
        "## Setup\n"
    )
    res = check_anchors(md)
    assert res["valid"] is False
    assert res["headings"] == ["overview", "setup", "setup-1"]
    assert res["broken_links"] == ["missing"]

    ok = check_anchors("# Hello\n[Link](#hello)\n")
    assert ok["valid"] is True
    assert ok["broken_links"] == []


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/check", json={"markdown_text": "# A\n[go](#a)"})
    assert res.status_code == 200
    assert res.json()["valid"] is True

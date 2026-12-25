from fastapi.testclient import TestClient
from mdfncheck.api import app
from mdfncheck.core import check_footnotes

client = TestClient(app)


def test_check_footnotes_valid_and_issues():
    valid = check_footnotes("Text[^1].\n\n[^1]: Note.\n")
    assert valid["valid"] is True
    assert valid["missing_definitions"] == []
    assert valid["unused_definitions"] == []

    issues = check_footnotes(
        "Ref[^1] and [^missing].\n```md\n[^ignored]\n```\n[^1]: Ok.\n[^unused]: Extra.\n"
    )
    assert issues["valid"] is False
    assert issues["missing_definitions"] == ["missing"]
    assert issues["unused_definitions"] == ["unused"]
    assert "ignored" not in issues["references"]


def test_check_footnotes_empty():
    assert check_footnotes("")["valid"] is True


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/check", json={"markdown_text": "Hi[^a]\n\n[^a]: Footnote"})
    assert res.status_code == 200
    assert res.json()["valid"] is True

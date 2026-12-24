from fastapi.testclient import TestClient
from mdcheck.api import app
from mdcheck.core import summarize_checklist

client = TestClient(app)


def test_summarize_mixed_checklist():
    md = (
        "# Plan\n"
        "- [x] First\n"
        "- [X] Second\n"
        "* [ ] Third\n"
        "  - [ ] Fourth\n"
        "Regular text\n"
    )
    res = summarize_checklist(md)
    assert res["total"] == 4
    assert res["done"] == 2
    assert res["open"] == 2
    assert res["percent_done"] == 50.0
    assert res["done_items"] == ["First", "Second"]
    assert res["open_items"] == ["Third", "Fourth"]


def test_summarize_empty_markdown():
    res = summarize_checklist("No tasks here.")
    assert res["total"] == 0
    assert res["percent_done"] == 0.0


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/summarize", json={"markdown_text": "- [x] Done\n- [ ] Todo"})
    assert res.status_code == 200
    assert res.json()["percent_done"] == 50.0

from __future__ import annotations

from fastapi.testclient import TestClient

from mdimgaudit.api import app
from mdimgaudit.core import audit_images

client = TestClient(app)


def test_audit_images_mixed() -> None:
    md = (
        "![Logo](./assets/logo.png)\n"
        "![](https://example.com/banner.png)\n"
        "![   ](https://example.com/ws.png)\n"
        "![Missing URL]()\n"
    )
    res = audit_images(md)
    assert res["total"] == 4
    assert res["missing_alt_count"] == 2
    assert res["empty_url_count"] == 1
    assert res["external_count"] == 2
    assert res["relative_count"] == 1
    assert res["images"][0] == {
        "alt": "Logo",
        "url": "./assets/logo.png",
        "kind": "relative",
        "issues": [],
    }
    assert res["images"][1]["issues"] == ["missing_alt"]
    assert res["images"][3]["issues"] == ["empty_url"]


def test_ignores_fenced_code_blocks() -> None:
    md = (
        "```markdown\n"
        "![Code Backticks](https://example.com/a.png)\n"
        "```\n"
        "~~~\n"
        "![Code Tildes](./b.png)\n"
        "~~~\n"
        "![Real](./real.png)\n"
    )
    res = audit_images(md)
    assert res["total"] == 1
    assert res["images"][0]["alt"] == "Real"


def test_api_health_index_and_audit() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Markdown Image Audit" in idx.text

    res = client.post("/audit", json={"markdown_text": "![](https://example.com/x.png)"})
    assert res.status_code == 200
    data = res.json()
    assert data["total"] == 1
    assert data["missing_alt_count"] == 1
    assert data["external_count"] == 1

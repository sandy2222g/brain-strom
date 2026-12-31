from __future__ import annotations

from fastapi.testclient import TestClient

from mdstripfm.api import app
from mdstripfm.core import strip_frontmatter

client = TestClient(app)


def test_strip_frontmatter_present() -> None:
    doc = "---\ntitle: Demo\ndate: 2026-01-01\n---\n# Title\nBody\n"
    res = strip_frontmatter(doc)
    assert res == {
        "body": "# Title\nBody\n",
        "stripped": True,
        "removed_lines": 4,
    }


def test_strip_frontmatter_absent_or_unclosed() -> None:
    plain = "# Heading\nBody\n"
    assert strip_frontmatter(plain) == {"body": plain, "stripped": False, "removed_lines": 0}

    unclosed = "---\ntitle: Broken\n# Body\n"
    assert strip_frontmatter(unclosed) == {
        "body": unclosed,
        "stripped": False,
        "removed_lines": 0,
    }


def test_api_health_index_and_strip() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Markdown Strip Frontmatter" in idx.text

    ok = client.post("/strip", json={"text": "---\na: 1\n---\nhello"})
    assert ok.status_code == 200
    assert ok.json() == {"body": "hello", "stripped": True, "removed_lines": 3}

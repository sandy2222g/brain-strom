"""Tests for text-extract-textwrap-indent."""

from fastapi.testclient import TestClient

from twindent import indent_text
from twindent.api import app


def test_indent_text() -> None:
    assert indent_text("a\nb", prefix="> ") == {"output": "> a\n> b", "lines": 2}
    assert indent_text("", prefix="  ") == {"output": "", "lines": 0}


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/indent", json={"text": "x\ny", "prefix": "  "})
    assert resp.status_code == 200
    assert resp.json() == {"output": "  x\n  y", "lines": 2}

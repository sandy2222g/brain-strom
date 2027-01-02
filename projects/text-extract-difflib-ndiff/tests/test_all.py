"""Tests for text-extract-difflib-ndiff."""

from fastapi.testclient import TestClient

from diffnd import ndiff_text
from diffnd.api import app


def test_ndiff_text() -> None:
    res = ndiff_text("a\nb", "a\nc")
    assert res["added"] == 1
    assert res["removed"] == 1
    assert res["unchanged"] == 1
    assert "+ c" in str(res["diff"])
    assert "- b" in str(res["diff"])


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/diff", json={"left": "x\ny", "right": "x\nz"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["added"] == 1
    assert data["removed"] == 1
    assert data["unchanged"] == 1

"""Tests for text-extract-difflib-ratio."""

from fastapi.testclient import TestClient

from diffrat import similarity_ratio
from diffrat.api import app


def test_similarity_ratio() -> None:
    assert similarity_ratio("hello", "hello") == {
        "ratio": 1.0,
        "percent": 100.0,
        "equal": True,
    }
    res = similarity_ratio("abc", "abd")
    assert res["equal"] is False
    assert 0.0 < float(res["ratio"]) < 1.0


def test_api() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    resp = client.post("/ratio", json={"left": "foo", "right": "foo"})
    assert resp.status_code == 200
    assert resp.json() == {"ratio": 1.0, "percent": 100.0, "equal": True}

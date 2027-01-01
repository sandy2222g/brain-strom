from __future__ import annotations

from fastapi.testclient import TestClient

from worddiff.api import app
from worddiff.core import diff_words

client = TestClient(app)


def test_diff_words() -> None:
    res = diff_words("the quick brown fox", "the fast brown fox")
    assert res["removed"] == ["quick"]
    assert res["added"] == ["fast"]
    assert res["equal"] is False
    assert 0.5 < res["similarity"] < 1.0

    same = diff_words("a b c", "a b c")
    assert same == {"similarity": 1.0, "added": [], "removed": [], "equal": True}


def test_api_health_index_and_diff() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Word Diff" in idx.text

    ok = client.post("/diff", json={"left": "hello world", "right": "hello there"})
    assert ok.status_code == 200
    assert ok.json()["removed"] == ["world"]
    assert ok.json()["added"] == ["there"]

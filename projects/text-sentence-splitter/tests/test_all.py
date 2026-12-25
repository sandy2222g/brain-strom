from __future__ import annotations

from fastapi.testclient import TestClient

from sentsplit.api import app
from sentsplit.core import split_sentences

client = TestClient(app)


def test_basic_sentences() -> None:
    res = split_sentences("Hello world. How are you? Great!")
    assert res["count"] == 3
    assert res["sentences"] == ["Hello world.", "How are you?", "Great!"]
    assert res["avg_words"] == 2.0


def test_preserves_abbreviations_and_decimals() -> None:
    text = "Dr. Smith met Mr. Jones at 3.14 p.m. Use e.g. Python vs. Go. Done."
    res = split_sentences(text)
    assert res["sentences"] == [
        "Dr. Smith met Mr. Jones at 3.14 p.m.",
        "Use e.g. Python vs. Go.",
        "Done.",
    ]
    assert res["count"] == 3


def test_empty_text() -> None:
    assert split_sentences("") == {"count": 0, "sentences": [], "avg_words": 0.0}
    assert split_sentences("   \n\t ") == {"count": 0, "sentences": [], "avg_words": 0.0}


def test_api_health_index_and_split() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Sentence Splitter" in idx.text

    res = client.post("/split", json={"text": "One. Two!"})
    assert res.status_code == 200
    assert res.json() == {"count": 2, "sentences": ["One.", "Two!"], "avg_words": 1.0}

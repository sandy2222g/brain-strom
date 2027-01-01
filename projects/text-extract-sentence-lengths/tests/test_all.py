from __future__ import annotations

from fastapi.testclient import TestClient

from sentlen.api import app
from sentlen.core import analyze_sentence_lengths

client = TestClient(app)


def test_analyze_sentence_lengths() -> None:
    res = analyze_sentence_lengths("Hi. One two three! Four five?")
    assert res == {
        "sentence_count": 3,
        "min_words": 1,
        "max_words": 3,
        "avg_words": 2.0,
        "word_counts": [1, 3, 2],
    }

    assert analyze_sentence_lengths("") == {
        "sentence_count": 0,
        "min_words": 0,
        "max_words": 0,
        "avg_words": 0.0,
        "word_counts": [],
    }


def test_api_health_index_and_analyze() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Sentence Length Analyzer" in idx.text

    ok = client.post("/analyze", json={"text": "One. Two three!"})
    assert ok.status_code == 200
    assert ok.json() == {
        "sentence_count": 2,
        "min_words": 1,
        "max_words": 2,
        "avg_words": 1.5,
        "word_counts": [1, 2],
    }

from __future__ import annotations

from fastapi.testclient import TestClient

from wordlen.api import app
from wordlen.core import word_length_histogram

client = TestClient(app)


def test_word_length_histogram() -> None:
    res = word_length_histogram("a to be cat!")
    assert res == {
        "histogram": {"1": 1, "2": 2, "3": 1},
        "total_words": 4,
        "avg_length": 2.0,
        "max_length": 3,
    }

    assert word_length_histogram("") == {
        "histogram": {},
        "total_words": 0,
        "avg_length": 0.0,
        "max_length": 0,
    }


def test_api_health_index_and_histogram() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Word Length Histogram" in idx.text

    ok = client.post("/histogram", json={"text": "hi hey"})
    assert ok.status_code == 200
    assert ok.json() == {
        "histogram": {"2": 1, "3": 1},
        "total_words": 2,
        "avg_length": 2.5,
        "max_length": 3,
    }

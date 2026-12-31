from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from wordcnt.api import app
from wordcnt.core import count_words

client = TestClient(app)


def test_count_words_and_min_length() -> None:
    res = count_words("Hello hello world! A fast API.")
    assert res["total_words"] == 6
    assert res["unique_words"] == 5
    assert res["longest_word"] == "Hello"
    assert res["avg_length"] > 0

    filtered = count_words("a to be or not", min_length=3)
    assert filtered == {
        "total_words": 1,
        "unique_words": 1,
        "longest_word": "not",
        "avg_length": 3.0,
    }


def test_empty_and_invalid_min_length() -> None:
    assert count_words("") == {
        "total_words": 0,
        "unique_words": 0,
        "longest_word": "",
        "avg_length": 0.0,
    }
    with pytest.raises(ValueError):
        count_words("hello", min_length=0)


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Word Counter" in idx.text

    ok = client.post("/count", json={"text": "one two two", "min_length": 1})
    assert ok.status_code == 200
    assert ok.json()["total_words"] == 3
    assert ok.json()["unique_words"] == 2

    bad = client.post("/count", json={"text": "hi", "min_length": 0})
    assert bad.status_code == 400

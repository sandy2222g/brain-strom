import pytest
from fastapi.testclient import TestClient
from ngramcnt.api import app
from ngramcnt.core import count_ngrams

client = TestClient(app)


def test_word_and_char_ngrams() -> None:
    word = count_ngrams("The cat sat. The cat ran!", n=2, mode="word", top_k=5)
    assert word["total_ngrams"] == 5
    assert word["top"][0] == {"gram": "the cat", "count": 2}

    char = count_ngrams("ababa", n=3, mode="char", top_k=5)
    assert char["total_ngrams"] == 3
    assert char["top"][0] == {"gram": "aba", "count": 2}

    empty = count_ngrams("   ", n=2, mode="word")
    assert empty["total_ngrams"] == 0
    assert empty["unique_ngrams"] == 0
    assert empty["top"] == []


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="Invalid mode"):
        count_ngrams("hello", mode="line")
    with pytest.raises(ValueError, match="n must be"):
        count_ngrams("hello", n=0)
    with pytest.raises(ValueError, match="top_k must be"):
        count_ngrams("hello", top_k=101)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Text N-gram Counter" in index_res.text

    ok_res = client.post("/count", json={"text": "a b a b", "n": 2, "mode": "word"})
    assert ok_res.status_code == 200
    assert ok_res.json()["top"][0] == {"gram": "a b", "count": 2}

    bad_res = client.post("/count", json={"text": "a b", "n": 9})
    assert bad_res.status_code == 400

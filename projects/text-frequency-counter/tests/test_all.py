import pytest
from fastapi.testclient import TestClient
from txtfreq.api import app
from txtfreq.core import count_frequencies

client = TestClient(app)


def test_count_words_bigrams_and_stopwords():
    text = "the cat and the cat sat on the mat"
    res = count_frequencies(text, top_n=3, ignore_stopwords=False)
    assert res["total_tokens"] == 9
    assert res["words"][0]["token"] == "the"
    assert res["words"][0]["count"] == 3
    assert res["bigrams"][0] == {"token": "the cat", "count": 2}

    no_stop = count_frequencies(text, top_n=5, ignore_stopwords=True)
    assert all(w["token"] != "the" for w in no_stop["words"])
    assert no_stop["words"][0]["token"] == "cat"


def test_empty_and_invalid_top_n():
    empty = count_frequencies("")
    assert empty["total_tokens"] == 0
    assert empty["words"] == []
    assert empty["bigrams"] == []

    with pytest.raises(ValueError):
        count_frequencies("hi", top_n=0)
    with pytest.raises(ValueError):
        count_frequencies("hi", top_n=101)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/count", json={"text": "a b a", "top_n": 2})
    assert ok.status_code == 200
    assert ok.json()["words"][0]["token"] == "a"

    assert client.post("/count", json={"text": "a", "top_n": 0}).status_code == 400

import pytest
from fastapi.testclient import TestClient
from textstats.api import app
from textstats.core import analyze_text

client = TestClient(app)


def test_analyze_empty_text():
    res = analyze_text("")
    assert res["chars"] == 0
    assert res["words"] == 0
    assert res["paragraphs"] == 0
    assert res["top_words"] == []


def test_analyze_multi_paragraph_and_top_words():
    text = "Hello world! Hello Python.\n\nHello again."
    res = analyze_text(text, wpm=200)
    assert res["words"] == 6
    assert res["unique_words"] == 4
    assert res["paragraphs"] == 2
    assert res["sentences"] == 3
    assert res["top_words"][0] == {"word": "hello", "count": 3}


def test_invalid_wpm_raises():
    with pytest.raises(ValueError):
        analyze_text("hello", wpm=0)
    with pytest.raises(ValueError):
        analyze_text("hello", wpm=-10)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/analyze", json={"text": "one two two", "wpm": 100})
    assert ok.status_code == 200
    assert ok.json()["words"] == 3

    assert client.post("/analyze", json={"text": "hi", "wpm": 0}).status_code == 400

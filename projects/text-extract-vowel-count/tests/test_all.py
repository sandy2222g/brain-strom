from __future__ import annotations

from fastapi.testclient import TestClient

from vowelcnt.api import app
from vowelcnt.core import count_vowels

client = TestClient(app)


def test_count_vowels() -> None:
    res = count_vowels("Hello, AEIOU! 123")
    assert res == {
        "vowels": 7,
        "consonants": 3,
        "by_vowel": {"a": 1, "e": 2, "i": 1, "o": 2, "u": 1},
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Vowel" in idx.text

    ok = client.post("/count", json={"text": "abcde"})
    assert ok.status_code == 200
    assert ok.json() == {
        "vowels": 2,
        "consonants": 3,
        "by_vowel": {"a": 1, "e": 1, "i": 0, "o": 0, "u": 0},
    }

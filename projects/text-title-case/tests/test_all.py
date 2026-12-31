from __future__ import annotations

from fastapi.testclient import TestClient

from titlecase.api import app
from titlecase.core import to_title_case

client = TestClient(app)


def test_to_title_case_minor_words() -> None:
    res = to_title_case("the lord of the rings and a guide to")
    assert res == {
        "output": "The Lord of the Rings and a Guide To",
        "word_count": 9,
    }


def test_empty_text() -> None:
    assert to_title_case("   ") == {"output": "", "word_count": 0}


def test_api_health_index_and_convert() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Title Case" in idx.text

    ok = client.post("/convert", json={"text": "war and peace"})
    assert ok.status_code == 200
    assert ok.json() == {"output": "War and Peace", "word_count": 3}

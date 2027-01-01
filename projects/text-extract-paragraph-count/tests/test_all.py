from __future__ import annotations

from fastapi.testclient import TestClient

from paracnt.api import app
from paracnt.core import count_paragraphs

client = TestClient(app)


def test_count_paragraphs() -> None:
    text = "one two\n\nthree four five\n\n\nsix"
    assert count_paragraphs(text) == {
        "paragraph_count": 3,
        "word_counts": [2, 3, 1],
        "avg_words": 2.0,
    }
    assert count_paragraphs("   \n\n  ") == {
        "paragraph_count": 0,
        "word_counts": [],
        "avg_words": 0.0,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Paragraph Counter" in idx.text

    ok = client.post("/count", json={"text": "a b\n\nc d e f"})
    assert ok.status_code == 200
    assert ok.json() == {"paragraph_count": 2, "word_counts": [2, 4], "avg_words": 3.0}

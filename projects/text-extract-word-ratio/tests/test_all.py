from __future__ import annotations

from fastapi.testclient import TestClient

from wordratio.api import app
from wordratio.core import lexical_diversity

client = TestClient(app)


def test_lexical_diversity() -> None:
    res = lexical_diversity("one two one three")
    assert res == {
        "total_words": 4,
        "unique_words": 3,
        "ratio": 0.75,
        "hapax_count": 2,
    }
    assert lexical_diversity("") == {
        "total_words": 0,
        "unique_words": 0,
        "ratio": 0.0,
        "hapax_count": 0,
    }


def test_api_health_index_and_analyze() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Lexical Diversity Analyzer" in idx.text

    ok = client.post("/analyze", json={"text": "a a b"})
    assert ok.status_code == 200
    assert ok.json() == {
        "total_words": 3,
        "unique_words": 2,
        "ratio": 0.6667,
        "hapax_count": 1,
    }

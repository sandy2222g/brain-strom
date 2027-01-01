from __future__ import annotations

from fastapi.testclient import TestClient

from asciirat.api import app
from asciirat.core import ascii_ratio

client = TestClient(app)


def test_ascii_ratio() -> None:
    assert ascii_ratio("") == {
        "total": 0,
        "ascii_count": 0,
        "non_ascii_count": 0,
        "ascii_pct": 100.0,
    }
    assert ascii_ratio("abcé") == {
        "total": 4,
        "ascii_count": 3,
        "non_ascii_count": 1,
        "ascii_pct": 75.0,
    }


def test_api_health_index_and_analyze() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "ASCII Ratio Analyzer" in idx.text

    ok = client.post("/analyze", json={"text": "aé"})
    assert ok.status_code == 200
    assert ok.json() == {
        "total": 2,
        "ascii_count": 1,
        "non_ascii_count": 1,
        "ascii_pct": 50.0,
    }

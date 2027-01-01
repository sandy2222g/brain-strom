from __future__ import annotations

from fastapi.testclient import TestClient

from linelen.api import app
from linelen.core import analyze_line_lengths

client = TestClient(app)


def test_analyze_line_lengths() -> None:
    res = analyze_line_lengths("a\nabc\nabcde")
    assert res == {
        "line_count": 3,
        "min_length": 1,
        "max_length": 5,
        "avg_length": 3.0,
        "lengths": [1, 3, 5],
    }

    assert analyze_line_lengths("") == {
        "line_count": 0,
        "min_length": 0,
        "max_length": 0,
        "avg_length": 0.0,
        "lengths": [],
    }


def test_api_health_index_and_analyze() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Line Length Analyzer" in idx.text

    ok = client.post("/analyze", json={"text": "hi\nhello"})
    assert ok.status_code == 200
    assert ok.json() == {
        "line_count": 2,
        "min_length": 2,
        "max_length": 5,
        "avg_length": 3.5,
        "lengths": [2, 5],
    }

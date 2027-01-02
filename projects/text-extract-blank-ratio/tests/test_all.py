from __future__ import annotations

from fastapi.testclient import TestClient

from blankrat.api import app
from blankrat.core import blank_line_ratio

client = TestClient(app)


def test_blank_line_ratio() -> None:
    assert blank_line_ratio("a\n\n  \nb") == {
        "total_lines": 4,
        "blank_lines": 2,
        "non_blank_lines": 2,
        "blank_pct": 50.0,
    }
    assert blank_line_ratio("") == {
        "total_lines": 0,
        "blank_lines": 0,
        "non_blank_lines": 0,
        "blank_pct": 0.0,
    }


def test_api_health_index_and_analyze() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Blank Line Ratio Analyzer" in idx.text

    ok = client.post("/analyze", json={"text": "a\n\nb"})
    assert ok.status_code == 200
    assert ok.json() == {
        "total_lines": 3,
        "blank_lines": 1,
        "non_blank_lines": 2,
        "blank_pct": 33.33,
    }

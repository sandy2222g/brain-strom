from __future__ import annotations

from fastapi.testclient import TestClient

from extdate.api import app
from extdate.core import extract_dates

client = TestClient(app)


def test_extract_dates_validates_calendar() -> None:
    text = "2026-01-15, 2026-02-30, 2026-12-31, 2026-01-15"
    assert extract_dates(text, unique=True) == {
        "dates": ["2026-01-15", "2026-12-31"],
        "count": 2,
    }
    assert extract_dates(text, unique=False)["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Dates" in idx.text

    ok = client.post("/extract", json={"text": "due 2026-05-01", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"dates": ["2026-05-01"], "count": 1}

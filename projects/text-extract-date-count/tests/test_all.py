from __future__ import annotations

from fastapi.testclient import TestClient

from datecnt.api import app
from datecnt.core import count_dates

client = TestClient(app)


def test_count_dates_sorted_and_validates() -> None:
    text = "2026-01-15 2026-12-31 2026-01-15 2026-02-30 2026-01-15 2026-12-31"
    res = count_dates(text)
    assert res == {
        "items": [
            {"date": "2026-01-15", "count": 3},
            {"date": "2026-12-31", "count": 2},
        ],
        "total": 5,
        "unique": 2,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Date Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "2026-05-01 2026-05-01"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"date": "2026-05-01", "count": 2}],
        "total": 2,
        "unique": 1,
    }

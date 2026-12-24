import pytest
from fastapi.testclient import TestClient

from shiftoverlap.api import app
from shiftoverlap.core import OverlapError, find_overlap

c = TestClient(app)


def test_find_overlap():
    members = [
        {"name": "A", "tz_offset": -5, "start": 9, "end": 17},
        {"name": "B", "tz_offset": 0, "start": 9, "end": 17},
    ]
    r = find_overlap(members)
    assert r["utc_hours"] == [14, 15, 16] and r["best_slot"] == 14


def test_validation():
    with pytest.raises(OverlapError):
        find_overlap([])


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    body = {"members": [{"name": "A", "tz_offset": 0, "start": 9, "end": 17}]}
    assert c.post("/api/overlap", json=body).json()["count"] == 8
    assert c.get("/").status_code == 200

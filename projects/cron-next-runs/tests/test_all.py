import pytest
from cronnext.api import app
from cronnext.core import next_runs
from fastapi.testclient import TestClient

client = TestClient(app)


def test_every_15_minutes():
    res = next_runs("*/15 * * * *", "2026-12-24T12:00:00", count=4)
    assert res["runs"] == [
        "2026-12-24T12:15:00",
        "2026-12-24T12:30:00",
        "2026-12-24T12:45:00",
        "2026-12-24T13:00:00",
    ]


def test_weekdays_at_9am():
    # 2026-12-25 is Friday, so next weekday after Fri is Mon 2026-12-28.
    res = next_runs("0 9 * * 1-5", "2026-12-25T08:00:00", count=2)
    assert res["runs"] == [
        "2026-12-25T09:00:00",
        "2026-12-28T09:00:00",
    ]


def test_invalid_inputs():
    with pytest.raises(ValueError):
        next_runs("* * *", "2026-12-24T12:00:00")
    with pytest.raises(ValueError):
        next_runs("99 * * * *", "2026-12-24T12:00:00")
    with pytest.raises(ValueError):
        next_runs("0 * * * *", "not-a-date")
    with pytest.raises(ValueError):
        next_runs("0 * * * *", "2026-12-24T12:00:00", count=0)
    with pytest.raises(ValueError):
        next_runs("0 * * * *", "2026-12-24T12:00:00", count=26)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/runs", json={"expr": "0 * * * *", "start_iso": "2026-12-24T12:00:00", "count": 2})
    assert ok.status_code == 200
    assert ok.json()["runs"] == ["2026-12-24T13:00:00", "2026-12-24T14:00:00"]

    assert client.post("/runs", json={"expr": "bad", "start_iso": "2026-12-24T12:00:00"}).status_code == 400

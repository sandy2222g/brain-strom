import pytest
from datediff.api import app
from datediff.core import diff_dates
from fastapi.testclient import TestClient

client = TestClient(app)


def test_same_forward_and_backward_dates():
    same = diff_dates("2026-12-24", "2026-12-24")
    assert same["direction"] == "same"
    assert same["days"] == 0
    assert same["business_days"] == 0

    fwd = diff_dates("2026-12-21", "2026-12-28")
    assert fwd["direction"] == "forward"
    assert fwd["days"] == 7
    assert fwd["weeks"] == 1
    assert fwd["remaining_days"] == 0
    assert fwd["business_days"] == 5
    assert fwd["weekend_days"] == 2
    assert fwd["hours"] == 168

    bwd = diff_dates("2026-12-28", "2026-12-21")
    assert bwd["direction"] == "backward"
    assert bwd["days"] == 7


def test_invalid_date_raises():
    with pytest.raises(ValueError):
        diff_dates("not-a-date", "2026-12-24")
    with pytest.raises(ValueError):
        diff_dates("2026-12-24", "2026-13-01")


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/diff", json={"start_iso": "2026-12-01", "end_iso": "2026-12-08"})
    assert ok.status_code == 200
    assert ok.json()["days"] == 7

    assert client.post("/diff", json={"start_iso": "bad", "end_iso": "2026-12-08"}).status_code == 400

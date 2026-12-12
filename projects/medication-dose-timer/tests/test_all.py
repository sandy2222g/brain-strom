from datetime import datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient

from medtimer.api import app
from medtimer.core import WINDOW, DoseError, log_dose, make_medicine, next_safe_at, status

c = TestClient(app)
NOW = datetime(2026, 11, 24, 12, 0, tzinfo=timezone.utc)


def med(interval: float = 6, cap: int = 4, doses: list[datetime] | None = None):
    m = make_medicine(1, "Test", interval, cap)
    m.doses = sorted(doses or [])
    return m


def test_interval_sets_next_safe_time():
    m = med(6, 4, [NOW - timedelta(hours=2)])
    assert next_safe_at(m, NOW) == NOW + timedelta(hours=4)


def test_safe_now_with_no_doses():
    m = med()
    assert next_safe_at(m, NOW) == NOW
    assert status(m, NOW)["safe_now"] is True


def test_daily_cap_waits_for_the_window_to_clear():
    doses = [NOW - timedelta(hours=h) for h in (20, 14, 8, 2)]
    m = med(1, 4, doses)
    assert next_safe_at(m, NOW) == NOW - timedelta(hours=20) + WINDOW


def test_status_counts_doses_in_last_24_hours():
    doses = [NOW - timedelta(hours=30), NOW - timedelta(hours=5)]
    s = status(med(1, 3, doses), NOW)
    assert s["doses_24h"] == 1 and s["remaining_24h"] == 2


def test_interval_warning_keeps_the_dose():
    m = med(6, 4, [NOW - timedelta(hours=2)])
    warnings = log_dose(m, NOW, NOW)
    assert any("minimum is 6 h" in w for w in warnings)
    assert len(m.doses) == 2


def test_cap_warning_keeps_the_dose():
    m = med(1, 2, [NOW - timedelta(hours=3), NOW - timedelta(hours=2)])
    warnings = log_dose(m, NOW, NOW)
    assert any("limit is 2" in w for w in warnings)
    assert len(m.doses) == 3


def test_clean_dose_has_no_warnings():
    m = med(6, 4, [NOW - timedelta(hours=10)])
    assert log_dose(m, NOW, NOW) == []


def test_future_and_old_doses_rejected():
    with pytest.raises(DoseError):
        log_dose(med(), NOW + timedelta(minutes=1), NOW)
    with pytest.raises(DoseError):
        log_dose(med(), NOW - timedelta(days=31), NOW)


def test_naive_timestamp_rejected():
    from medtimer.core import as_utc

    with pytest.raises(DoseError):
        as_utc(datetime(2026, 11, 24, 12, 0))


def test_api_flow():
    r = c.post("/api/medicines", json={"name": "Test pill", "min_interval_h": 4, "max_per_24h": 3})
    assert r.status_code == 200
    mid = r.json()["id"]
    first = c.post(f"/api/medicines/{mid}/doses", json={})
    assert first.status_code == 200 and first.json()["warnings"] == []
    second = c.post(f"/api/medicines/{mid}/doses", json={})
    assert second.json()["warnings"], "a dose straight after another should warn"
    s = c.get(f"/api/medicines/{mid}/status").json()
    assert s["safe_now"] is False and s["doses_24h"] == 2 and s["remaining_24h"] == 1
    assert len(s["doses"]) == 2


def test_api_validation_and_missing():
    assert c.post("/api/medicines", json={"name": "", "min_interval_h": 4, "max_per_24h": 3}).status_code == 422
    assert c.post("/api/medicines", json={"name": "x", "min_interval_h": 4, "max_per_24h": 99}).status_code == 422
    assert c.get("/api/medicines/999/status").status_code == 404
    mid = c.get("/api/medicines").json()[0]["id"]
    assert c.get(f"/api/medicines/{mid}/status?now=nope").status_code == 422


def test_seeded_demo_medicines_present():
    assert len(c.get("/api/medicines").json()) >= 2


def test_index_page():
    html = c.get("/").text
    assert "Not medical advice" in html
    assert "prefers-color-scheme: dark" in html
    assert c.get("/health").json() == {"status": "ok"}

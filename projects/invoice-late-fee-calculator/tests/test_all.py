import pytest
from fastapi.testclient import TestClient

from latefee.api import app
from latefee.core import FeeError, calculate_late_fee

c = TestClient(app)


def test_not_overdue_within_grace():
    r = calculate_late_fee(1000, "2026-11-01", "2026-11-05", flat_fee=25, annual_rate_pct=12, grace_days=5)
    assert r["days_late"] == 0 and r["total"] == 1000.0


def test_overdue_with_fee_and_interest():
    r = calculate_late_fee(1000, "2026-11-01", "2026-12-01", flat_fee=25, annual_rate_pct=12, grace_days=0)
    assert r["days_late"] == 30 and r["flat_fee"] == 25.0 and r["total"] > 1025.0


def test_validation():
    with pytest.raises(FeeError):
        calculate_late_fee(-10, "2026-11-01", "2026-12-01")
    with pytest.raises(FeeError):
        calculate_late_fee(100, "bad-date", "2026-12-01")


def test_api():
    assert c.get("/health").json() == {"status": "ok"}
    r = c.post("/api/late-fee", json={"amount": 500, "due_date": "2026-01-01", "today": "2026-02-01", "flat_fee": 10})
    assert r.status_code == 200 and r.json()["total"] == 510.0
    assert c.get("/").status_code == 200

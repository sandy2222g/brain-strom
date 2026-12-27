from fastapi.testclient import TestClient

from toolledger.api import _LOANS, app
from toolledger.core import evaluate_loans

c = TestClient(app)


def test_evaluate_loans():
    loan = {"tool": "Drill", "borrower": "Sam", "due_date": "2026-11-01", "returned": False}
    r = evaluate_loans([loan], "2026-12-01")
    assert r[0]["status"] == "overdue"


def test_api():
    _LOANS.clear()
    assert c.get("/health").json() == {"status": "ok"}
    r = c.post("/api/loans", json={"tool": "Saw", "borrower": "Alex", "due_date": "2026-12-31"})
    assert r.status_code == 200
    lid = r.json()["id"]
    assert c.get("/api/loans", params={"today": "2026-12-20"}).json()["loans"][0]["status"] == "out"
    assert c.post(f"/api/loans/{lid}/return").json()["returned"] is True
    assert c.get("/").status_code == 200

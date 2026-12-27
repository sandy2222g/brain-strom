from fastapi.testclient import TestClient
from hdraudit.api import app
from hdraudit.core import audit_headers

client = TestClient(app)


def test_audit_full_score():
    raw = """HTTP/2 200
Strict-Transport-Security: max-age=31536000
Content-Security-Policy: default-src 'self'
X-Content-Type-Options: nosniff
X-Frame-Options: DENY
Referrer-Policy: no-referrer
Permissions-Policy: geolocation=()
"""
    res = audit_headers(raw)
    assert res["score"] == 100
    assert res["grade"] == "A"
    assert res["missing"] == []
    assert res["warnings"] == []


def test_audit_missing_and_warnings():
    raw = """HTTP/1.1 200 OK
SERVER: apache
X-Powered-By: Express
x-content-type-options: nosniff
"""
    res = audit_headers(raw)
    assert res["present"] == ["x-content-type-options"]
    assert len(res["missing"]) == 5
    assert res["warnings"] == ["server: apache", "x-powered-by: Express"]
    assert res["score"] == 7
    assert res["grade"] == "F"


def test_api_health_index_and_audit():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200
    res = client.post("/audit", json={"raw_headers": "X-Frame-Options: DENY"})
    assert res.status_code == 200
    assert res.json()["present"] == ["x-frame-options"]

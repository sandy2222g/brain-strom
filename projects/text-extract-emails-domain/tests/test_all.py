from __future__ import annotations

from fastapi.testclient import TestClient

from emaildom.api import app
from emaildom.core import group_emails_by_domain

client = TestClient(app)


def test_group_emails_by_domain() -> None:
    text = "Alice@example.com bob@acme.org alice@example.com carol@example.com"
    res = group_emails_by_domain(text)
    assert res == {
        "domains": {
            "acme.org": ["bob@acme.org"],
            "example.com": ["alice@example.com", "carol@example.com"],
        },
        "domain_count": 2,
        "email_count": 3,
    }


def test_api_health_index_and_group() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Emails Grouped by Domain" in idx.text

    ok = client.post("/group", json={"text": "a@b.co c@a.io"})
    assert ok.status_code == 200
    assert ok.json()["domain_count"] == 2
    assert ok.json()["email_count"] == 2

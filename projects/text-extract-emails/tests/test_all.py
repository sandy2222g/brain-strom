from __future__ import annotations

from fastapi.testclient import TestClient

from extemail.api import app
from extemail.core import extract_emails

client = TestClient(app)


def test_extract_emails_unique_and_non_unique() -> None:
    text = "Mail alice@example.com, ALICE@example.com, and bob@acme.org."
    uniq = extract_emails(text, unique=True)
    assert uniq == {
        "emails": ["alice@example.com", "bob@acme.org"],
        "count": 2,
        "domains": ["example.com", "acme.org"],
    }

    all_found = extract_emails(text, unique=False)
    assert all_found["count"] == 3
    assert all_found["domains"] == ["example.com", "acme.org"]


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Emails" in idx.text

    ok = client.post("/extract", json={"text": "hi a@b.co and c@d.io", "unique": True})
    assert ok.status_code == 200
    assert ok.json()["count"] == 2

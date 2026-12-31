from __future__ import annotations

from fastapi.testclient import TestClient

from emailcnt.api import app
from emailcnt.core import count_emails

client = TestClient(app)


def test_count_emails_sorted() -> None:
    text = "Alice@a.co bob@b.co alice@a.co c@c.co bob@b.co alice@a.co"
    res = count_emails(text)
    assert res == {
        "items": [
            {"email": "alice@a.co", "count": 3},
            {"email": "bob@b.co", "count": 2},
            {"email": "c@c.co", "count": 1},
        ],
        "total": 6,
        "unique": 3,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Email Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "a@x.io A@x.io"})
    assert ok.status_code == 200
    assert ok.json() == {"items": [{"email": "a@x.io", "count": 2}], "total": 2, "unique": 1}

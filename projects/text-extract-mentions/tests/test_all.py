from __future__ import annotations

from fastapi.testclient import TestClient

from extmention.api import app
from extmention.core import extract_mentions

client = TestClient(app)


def test_extract_mentions_ignores_emails() -> None:
    text = "Ping @Alice, @bob_1, (@alice) or mail alice@example.com."
    assert extract_mentions(text, lowercase=False, unique=True) == {
        "mentions": ["@Alice", "@bob_1"],
        "count": 2,
    }
    assert extract_mentions(text, lowercase=True, unique=True) == {
        "mentions": ["@alice", "@bob_1"],
        "count": 2,
    }
    assert extract_mentions(text, lowercase=False, unique=False)["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Mentions" in idx.text

    ok = client.post("/extract", json={"text": "@Dev @dev mail@a.io", "lowercase": True})
    assert ok.status_code == 200
    assert ok.json() == {"mentions": ["@dev"], "count": 1}

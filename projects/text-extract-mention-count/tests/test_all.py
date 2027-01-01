from __future__ import annotations

from fastapi.testclient import TestClient

from mentcnt.api import app
from mentcnt.core import count_mentions

client = TestClient(app)


def test_count_mentions_sorted_and_ignores_emails() -> None:
    text = "@Alice @bob @alice @carol @Alice alice@example.com"
    res = count_mentions(text)
    assert res == {
        "items": [
            {"mention": "@alice", "count": 3},
            {"mention": "@bob", "count": 1},
            {"mention": "@carol", "count": 1},
        ],
        "total": 5,
        "unique": 3,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Mention Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "@Dev @dev mail@a.io"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"mention": "@dev", "count": 2}],
        "total": 2,
        "unique": 1,
    }

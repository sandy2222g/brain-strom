from __future__ import annotations

from fastapi.testclient import TestClient

from urlhosts.api import app
from urlhosts.core import count_url_hosts

client = TestClient(app)


def test_count_url_hosts_sorted() -> None:
    text = "https://b.test/1 https://a.test/1 https://B.test/2 http://c.test/1"
    res = count_url_hosts(text)
    assert res == {
        "hosts": [
            {"host": "b.test", "count": 2},
            {"host": "a.test", "count": 1},
            {"host": "c.test", "count": 1},
        ],
        "total_urls": 4,
        "unique_hosts": 3,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract URL Hosts" in idx.text

    ok = client.post("/count", json={"text": "https://x.io/a https://x.io/b"})
    assert ok.status_code == 200
    assert ok.json() == {
        "hosts": [{"host": "x.io", "count": 2}],
        "total_urls": 2,
        "unique_hosts": 1,
    }

from __future__ import annotations

from fastapi.testclient import TestClient

from urlscheme.api import app
from urlscheme.core import count_url_schemes

client = TestClient(app)


def test_count_url_schemes() -> None:
    text = "https://a.test HTTPS://b.test http://c.test ftp://d.test/x"
    assert count_url_schemes(text) == {
        "schemes": {"ftp": 1, "http": 1, "https": 2},
        "total": 4,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "URL Scheme Counter" in idx.text

    ok = client.post("/count", json={"text": "ws://a.test wss://b.test ws://c.test"})
    assert ok.status_code == 200
    assert ok.json() == {"schemes": {"ws": 2, "wss": 1}, "total": 3}

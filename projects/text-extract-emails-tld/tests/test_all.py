from __future__ import annotations

from fastapi.testclient import TestClient

from emailtld.api import app
from emailtld.core import count_email_tlds

client = TestClient(app)


def test_count_email_tlds() -> None:
    text = "a@x.COM b@y.org c@z.io d@w.com"
    assert count_email_tlds(text) == {
        "tlds": {"com": 2, "io": 1, "org": 1},
        "total": 4,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Email TLD Counter" in idx.text

    ok = client.post("/count", json={"text": "u@a.dev v@b.dev w@c.net"})
    assert ok.status_code == 200
    assert ok.json() == {"tlds": {"dev": 2, "net": 1}, "total": 3}

from __future__ import annotations

from fastapi.testclient import TestClient

from extip.api import app
from extip.core import extract_ipv4

client = TestClient(app)


def test_extract_ipv4_validation_and_private_count() -> None:
    text = "a=192.168.1.1 b=999.0.0.1 c=8.8.8.8 d=192.168.1.1 e=10.0.0.2"
    uniq = extract_ipv4(text, unique=True)
    assert uniq == {
        "ips": ["192.168.1.1", "8.8.8.8", "10.0.0.2"],
        "count": 3,
        "private_count": 2,
    }

    all_found = extract_ipv4(text, unique=False)
    assert all_found["count"] == 4
    assert all_found["private_count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract IPv4" in idx.text

    ok = client.post("/extract", json={"text": "127.0.0.1 and 1.1.1.1", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"ips": ["127.0.0.1", "1.1.1.1"], "count": 2, "private_count": 1}

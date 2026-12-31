from __future__ import annotations

from fastapi.testclient import TestClient

from extipv6.api import app
from extipv6.core import extract_ipv6

client = TestClient(app)


def test_extract_ipv6_compresses_and_dedupes() -> None:
    text = "a=2001:0db8:0000:0000:0000:0000:0000:0001 b=2001:db8::1 c=::1"
    assert extract_ipv6(text, unique=True) == {
        "ips": ["2001:db8::1", "::1"],
        "count": 2,
    }
    assert extract_ipv6(text, unique=False)["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract IPv6" in idx.text

    ok = client.post("/extract", json={"text": "host fe80::1", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"ips": ["fe80::1"], "count": 1}

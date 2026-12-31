from __future__ import annotations

from fastapi.testclient import TestClient

from extcidr.api import app
from extcidr.core import extract_cidrs

client = TestClient(app)


def test_extract_cidrs_normalizes_and_validates() -> None:
    text = "a=192.168.1.5/24 b=192.168.1.0/24 c=10.0.0.0/8 d=10.0.0.1/99"
    assert extract_cidrs(text, unique=True) == {
        "cidrs": ["192.168.1.0/24", "10.0.0.0/8"],
        "count": 2,
    }
    assert extract_cidrs(text, unique=False)["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract IPv4 CIDR" in idx.text

    ok = client.post("/extract", json={"text": "net 172.16.0.1/16", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"cidrs": ["172.16.0.0/16"], "count": 1}

from __future__ import annotations

from fastapi.testclient import TestClient

from extmac.api import app
from extmac.core import extract_macs

client = TestClient(app)


def test_extract_macs_all_formats() -> None:
    text = "00:1a:2b:3c:4d:5e and 00-1A-2B-3C-4D-5E and aa11.bb22.cc33"
    assert extract_macs(text, unique=True) == {
        "macs": ["00:1A:2B:3C:4D:5E", "AA:11:BB:22:CC:33"],
        "count": 2,
    }
    assert extract_macs(text, unique=False)["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract MAC" in idx.text

    ok = client.post("/extract", json={"text": "aa11.bb22.cc33", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"macs": ["AA:11:BB:22:CC:33"], "count": 1}

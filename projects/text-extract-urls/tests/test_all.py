from __future__ import annotations

from fastapi.testclient import TestClient

from exturl.api import app
from exturl.core import extract_urls

client = TestClient(app)


def test_extract_urls_and_trailing_punct() -> None:
    text = "See https://example.com/a, (https://example.com/a), and http://test.org/b."
    uniq = extract_urls(text, unique=True)
    assert uniq == {
        "urls": ["https://example.com/a", "http://test.org/b"],
        "count": 2,
        "hosts": ["example.com", "test.org"],
    }

    all_found = extract_urls(text, unique=False)
    assert all_found["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract URLs" in idx.text

    ok = client.post("/extract", json={"text": "https://a.test/x.", "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"urls": ["https://a.test/x"], "count": 1, "hosts": ["a.test"]}

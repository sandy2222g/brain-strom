from __future__ import annotations

from fastapi.testclient import TestClient

from exthash.api import app
from exthash.core import extract_hashtags

client = TestClient(app)


def test_extract_hashtags_options() -> None:
    text = "#Python is fun #FastAPI #python #123 https://example.com/#frag"
    assert extract_hashtags(text, lowercase=False, unique=True) == {
        "tags": ["#Python", "#FastAPI"],
        "count": 2,
    }
    assert extract_hashtags(text, lowercase=True, unique=True) == {
        "tags": ["#python", "#fastapi"],
        "count": 2,
    }
    assert extract_hashtags(text, lowercase=False, unique=False)["count"] == 3


def test_api_health_index_and_extract() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Text Extract Hashtags" in idx.text

    ok = client.post("/extract", json={"text": "#A #b #a", "lowercase": True, "unique": True})
    assert ok.status_code == 200
    assert ok.json() == {"tags": ["#a", "#b"], "count": 2}

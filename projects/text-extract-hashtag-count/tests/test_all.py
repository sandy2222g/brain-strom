from __future__ import annotations

from fastapi.testclient import TestClient

from hashcnt.api import app
from hashcnt.core import count_hashtags

client = TestClient(app)


def test_count_hashtags_sorted() -> None:
    text = "#Python #FastAPI #python #api #Python #API #123 https://a.test/#frag"
    res = count_hashtags(text)
    assert res == {
        "items": [
            {"tag": "#python", "count": 3},
            {"tag": "#api", "count": 2},
            {"tag": "#fastapi", "count": 1},
        ],
        "total": 6,
        "unique": 3,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Hashtag Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "#Go #go #Rust"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"tag": "#go", "count": 2}, {"tag": "#rust", "count": 1}],
        "total": 3,
        "unique": 2,
    }

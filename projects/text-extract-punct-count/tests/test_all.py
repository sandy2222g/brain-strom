from __future__ import annotations

from fastapi.testclient import TestClient

from punctcnt.api import app
from punctcnt.core import count_punctuation

client = TestClient(app)


def test_count_punctuation() -> None:
    res = count_punctuation("Hi, world! Yes, really!!")
    assert res == {
        "total": 5,
        "by_char": {"!": 3, ",": 2},
        "most_common": "!",
    }

    empty = count_punctuation("no punctuation here")
    assert empty == {"total": 0, "by_char": {}, "most_common": None}


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Punctuation Counter" in idx.text

    ok = client.post("/count", json={"text": "a,b,c."})
    assert ok.status_code == 200
    assert ok.json() == {"total": 3, "by_char": {",": 2, ".": 1}, "most_common": ","}

from __future__ import annotations

from fastapi.testclient import TestClient

from semvcnt.api import app
from semvcnt.core import count_semver

client = TestClient(app)


def test_count_semver_sorted() -> None:
    text = "1.2.3 2.0.0 1.2.3 v1.0.0-alpha.1 1.2.3 2.0.0"
    res = count_semver(text)
    assert res == {
        "items": [
            {"version": "1.2.3", "count": 3},
            {"version": "2.0.0", "count": 2},
            {"version": "v1.0.0-alpha.1", "count": 1},
        ],
        "total": 6,
        "unique": 3,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "SemVer Frequency Counter" in idx.text

    ok = client.post("/count", json={"text": "0.1.0 0.1.0 1.0.0"})
    assert ok.status_code == 200
    assert ok.json() == {
        "items": [{"version": "0.1.0", "count": 2}, {"version": "1.0.0", "count": 1}],
        "total": 3,
        "unique": 2,
    }

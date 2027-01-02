from __future__ import annotations

from fastapi.testclient import TestClient

from casecnt.api import app
from casecnt.core import count_letter_case

client = TestClient(app)


def test_count_letter_case() -> None:
    assert count_letter_case("ABcdef123!") == {
        "total_letters": 6,
        "uppercase": 2,
        "lowercase": 4,
        "upper_pct": 33.33,
    }
    assert count_letter_case("12345!") == {
        "total_letters": 0,
        "uppercase": 0,
        "lowercase": 0,
        "upper_pct": 0.0,
    }


def test_api_health_index_and_count() -> None:
    assert client.get("/health").json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "Letter Case Counter" in idx.text

    ok = client.post("/count", json={"text": "Ab"})
    assert ok.status_code == 200
    assert ok.json() == {
        "total_letters": 2,
        "uppercase": 1,
        "lowercase": 1,
        "upper_pct": 50.0,
    }

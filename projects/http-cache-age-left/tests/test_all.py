import pytest
from fastapi.testclient import TestClient

from cacheleft.api import app
from cacheleft.core import compute_freshness

client = TestClient(app)


def test_compute_freshness() -> None:
    assert compute_freshness(300, age=120) == {
        "effective_ttl": 300,
        "remaining_seconds": 180,
        "fresh": True,
    }
    assert compute_freshness(300, age=500) == {
        "effective_ttl": 300,
        "remaining_seconds": 0,
        "fresh": False,
    }
    assert compute_freshness(60, age=100, s_maxage=200, shared_cache=True) == {
        "effective_ttl": 200,
        "remaining_seconds": 100,
        "fresh": True,
    }


def test_compute_freshness_validation() -> None:
    with pytest.raises(ValueError, match="max_age"):
        compute_freshness(-1)
    with pytest.raises(ValueError, match="age"):
        compute_freshness(10, age=-1)
    with pytest.raises(ValueError, match="s_maxage"):
        compute_freshness(10, s_maxage=-5)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Cache Freshness Calculator" in client.get("/").text
    ok = client.post("/compute", json={"max_age": 100, "age": 25})
    assert ok.status_code == 200
    assert ok.json() == {"effective_ttl": 100, "remaining_seconds": 75, "fresh": True}

    bad = client.post("/compute", json={"max_age": -1})
    assert bad.status_code == 400

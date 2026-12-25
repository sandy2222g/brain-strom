import pytest
from fastapi.testclient import TestClient
from retrybackoff.api import app
from retrybackoff.core import compute_schedule

client = TestClient(app)


def test_strategies_and_capping():
    assert compute_schedule(3, 100, "fixed")["delays_ms"] == [100, 100, 100]
    assert compute_schedule(3, 100, "linear")["delays_ms"] == [100, 200, 300]
    exp = compute_schedule(4, 100, "exponential", max_ms=500)
    assert exp["delays_ms"] == [100, 200, 400, 500]
    assert exp["total_wait_ms"] == 1200
    assert exp["total_wait_s"] == 1.2


def test_invalid_inputs():
    with pytest.raises(ValueError):
        compute_schedule(strategy="fib")
    with pytest.raises(ValueError):
        compute_schedule(attempts=0)
    with pytest.raises(ValueError):
        compute_schedule(attempts=21)
    with pytest.raises(ValueError):
        compute_schedule(base_ms=0)
    with pytest.raises(ValueError):
        compute_schedule(base_ms=500, max_ms=100)


def test_api_endpoints():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/schedule", json={"attempts": 3, "base_ms": 200, "strategy": "exponential"})
    assert ok.status_code == 200
    assert ok.json()["delays_ms"] == [200, 400, 800]

    assert client.post("/schedule", json={"strategy": "bad"}).status_code == 400

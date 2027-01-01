import pytest
from fastapi.testclient import TestClient

from rdelay.api import app
from rdelay.core import calc_backoff_delay

client = TestClient(app)


def test_calc_backoff_delay() -> None:
    assert calc_backoff_delay(1, 500, 30000) == {
        "attempt": 1,
        "delay_ms": 500,
        "delay_s": 0.5,
        "capped": False,
    }
    assert calc_backoff_delay(3, 500, 30000)["delay_ms"] == 2000
    capped = calc_backoff_delay(10, 500, 10000)
    assert capped == {"attempt": 10, "delay_ms": 10000, "delay_s": 10.0, "capped": True}


def test_calc_backoff_delay_validation() -> None:
    with pytest.raises(ValueError, match="attempt"):
        calc_backoff_delay(0)
    with pytest.raises(ValueError, match="base_ms"):
        calc_backoff_delay(1, base_ms=0)
    with pytest.raises(ValueError, match="cap_ms"):
        calc_backoff_delay(1, base_ms=500, cap_ms=100)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    assert "HTTP Retry Delay Calculator" in client.get("/").text
    ok = client.post("/calc", json={"attempt": 2, "base_ms": 250, "cap_ms": 5000})
    assert ok.status_code == 200
    assert ok.json()["delay_ms"] == 500

    bad = client.post("/calc", json={"attempt": 0})
    assert bad.status_code == 400

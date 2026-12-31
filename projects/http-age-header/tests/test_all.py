import pytest
from agehdr.api import app
from agehdr.core import compute_age
from fastapi.testclient import TestClient

client = TestClient(app)


def test_compute_age_cases() -> None:
    fresh = compute_age(120, 300)
    assert fresh == {
        "age": 120,
        "max_age": 300,
        "remaining_seconds": 180,
        "fresh": True,
        "percent_used": 40.0,
    }

    stale = compute_age(400, 300)
    assert stale["fresh"] is False
    assert stale["remaining_seconds"] == 0

    zero_max = compute_age(0, 0)
    assert zero_max["fresh"] is False
    assert zero_max["percent_used"] == 100.0


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="age_seconds"):
        compute_age(-1, 10)
    with pytest.raises(ValueError, match="max_age_seconds"):
        compute_age(0, -1)


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Age Header Calculator" in index_res.text

    ok_res = client.post("/compute", json={"age_seconds": 50, "max_age_seconds": 200})
    assert ok_res.status_code == 200
    assert ok_res.json()["remaining_seconds"] == 150

    bad_res = client.post("/compute", json={"age_seconds": -5, "max_age_seconds": 100})
    assert bad_res.status_code == 400

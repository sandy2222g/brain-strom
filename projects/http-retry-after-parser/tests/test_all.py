import pytest
from fastapi.testclient import TestClient
from retryafter.api import app
from retryafter.core import parse_retry_after

client = TestClient(app)


def test_parse_retry_after_cases() -> None:
    sec = parse_retry_after("120")
    assert sec == {"kind": "seconds", "delay_seconds": 120, "iso_utc": None, "raw": "120"}

    prefixed = parse_retry_after("Retry-After: 30")
    assert prefixed["delay_seconds"] == 30

    http_dt = parse_retry_after("Wed, 21 Oct 2015 07:28:00 GMT")
    assert http_dt["kind"] == "http_date"
    assert http_dt["delay_seconds"] is None
    assert http_dt["iso_utc"] == "2015-10-21T07:28:00Z"


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_retry_after("   ")
    with pytest.raises(ValueError, match="non-negative"):
        parse_retry_after("-5")
    with pytest.raises(ValueError, match="Invalid"):
        parse_retry_after("not-a-date")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "HTTP Retry-After Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "60"})
    assert ok_res.status_code == 200
    assert ok_res.json()["delay_seconds"] == 60

    bad_res = client.post("/parse", json={"header": "-1"})
    assert bad_res.status_code == 400

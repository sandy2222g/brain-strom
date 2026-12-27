import pytest
from durstudio.api import app
from durstudio.core import parse_duration
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_compound_fractional_and_ms():
    res = parse_duration("2h 30m 15s")
    assert res["total_seconds"] == 9015.0
    assert res["total_ms"] == 9015000
    assert res["clock"] == "02:30:15"
    assert res["iso8601"] == "PT2H30M15S"

    frac = parse_duration("1.5h")
    assert frac["total_seconds"] == 5400.0
    assert frac["human"] == "1h 30m"

    ms = parse_duration("500ms")
    assert ms["total_ms"] == 500
    assert ms["iso8601"] == "PT0.5S"


def test_parse_invalid_raises():
    with pytest.raises(ValueError):
        parse_duration("   ")
    with pytest.raises(ValueError):
        parse_duration("2h bogus")


def test_api_health_index_and_parse():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/").status_code == 200

    ok = client.post("/parse", json={"text": "90s"})
    assert ok.status_code == 200
    assert ok.json()["human"] == "1m 30s"

    assert client.post("/parse", json={"text": "nope"}).status_code == 400

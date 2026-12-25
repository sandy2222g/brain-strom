from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from httpdate.api import app
from httpdate.core import from_http_date, to_http_date

client = TestClient(app)


def test_to_http_date_from_iso_z() -> None:
    result = to_http_date("2024-01-15T12:30:00Z")
    assert result == {
        "http_date": "Mon, 15 Jan 2024 12:30:00 GMT",
        "iso_utc": "2024-01-15T12:30:00Z",
        "epoch_s": 1705321800,
    }


def test_to_http_date_from_iso_with_offset() -> None:
    result = to_http_date("2024-01-15T14:30:00+02:00")
    assert result["http_date"] == "Mon, 15 Jan 2024 12:30:00 GMT"
    assert result["iso_utc"] == "2024-01-15T12:30:00Z"
    assert result["epoch_s"] == 1705321800


def test_to_http_date_from_epoch() -> None:
    result = to_http_date("1705321800")
    assert result == {
        "http_date": "Mon, 15 Jan 2024 12:30:00 GMT",
        "iso_utc": "2024-01-15T12:30:00Z",
        "epoch_s": 1705321800,
    }


def test_from_http_date_valid() -> None:
    result = from_http_date("Mon, 15 Jan 2024 12:30:00 GMT")
    assert result == {
        "http_date": "Mon, 15 Jan 2024 12:30:00 GMT",
        "iso_utc": "2024-01-15T12:30:00Z",
        "epoch_s": 1705321800,
    }


@pytest.mark.parametrize("bad", ["", "   ", "not-a-date", "999999999999999999"])
def test_to_http_date_invalid(bad: str) -> None:
    with pytest.raises(ValueError):
        to_http_date(bad)


@pytest.mark.parametrize("bad", ["", "   ", "definitely not an http date"])
def test_from_http_date_invalid(bad: str) -> None:
    with pytest.raises(ValueError):
        from_http_date(bad)


def test_api_health_and_index() -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

    idx = client.get("/")
    assert idx.status_code == 200
    assert "HTTP-Date Converter" in idx.text


def test_api_to_http_ok_and_400() -> None:
    res = client.post("/to-http", json={"value": "2024-01-15T12:30:00Z"})
    assert res.status_code == 200
    assert res.json()["http_date"] == "Mon, 15 Jan 2024 12:30:00 GMT"

    bad = client.post("/to-http", json={"value": "nope"})
    assert bad.status_code == 400


def test_api_from_http_ok_and_400() -> None:
    res = client.post("/from-http", json={"value": "Mon, 15 Jan 2024 12:30:00 GMT"})
    assert res.status_code == 200
    assert res.json()["epoch_s"] == 1705321800

    bad = client.post("/from-http", json={"value": "nope"})
    assert bad.status_code == 400

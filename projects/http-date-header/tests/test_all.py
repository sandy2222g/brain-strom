import pytest
from datehdr.api import app
from datehdr.core import build_date_headers
from fastapi.testclient import TestClient

client = TestClient(app)


def test_build_date_headers_cases() -> None:
    res = build_date_headers(now_iso="2025-01-01T12:00:00Z", max_age_seconds=3600)
    assert res == {
        "date": "Wed, 01 Jan 2025 12:00:00 GMT",
        "expires": "Wed, 01 Jan 2025 13:00:00 GMT",
        "last_modified": "Wed, 01 Jan 2025 12:00:00 GMT",
        "cache_control": "public, max-age=3600",
    }

    zero = build_date_headers(now_iso="2025-01-01T12:00:00Z", max_age_seconds=0)
    assert zero["cache_control"] == "no-cache"
    assert zero["expires"] == zero["date"]


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        build_date_headers(max_age_seconds=-5)
    with pytest.raises(ValueError, match="Invalid ISO-8601"):
        build_date_headers(now_iso="not-a-date")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Date Header Generator" in index_res.text

    ok_res = client.post("/build", json={"now_iso": "2025-01-01T00:00:00Z", "max_age_seconds": 60})
    assert ok_res.status_code == 200
    assert ok_res.json()["date"] == "Wed, 01 Jan 2025 00:00:00 GMT"

    bad_res = client.post("/build", json={"max_age_seconds": -1})
    assert bad_res.status_code == 400

import pytest
from fastapi.testclient import TestClient
from ifrange.api import app
from ifrange.core import check_if_range

client = TestClient(app)


def test_check_if_range_cases() -> None:
    etag_ok = check_if_range('"v1"', current_etag='"v1"')
    assert etag_ok == {"send_partial": True, "status_code": 206, "mode": "etag"}

    etag_weak = check_if_range('W/"v1"', current_etag='W/"v1"')
    assert etag_weak == {"send_partial": False, "status_code": 200, "mode": "etag"}

    dt = "Wed, 21 Oct 2015 07:28:00 GMT"
    date_ok = check_if_range(dt, last_modified=dt)
    assert date_ok == {"send_partial": True, "status_code": 206, "mode": "date"}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        check_if_range("   ")
    with pytest.raises(ValueError, match="Invalid HTTP-date"):
        check_if_range("not-a-date", last_modified="Wed, 21 Oct 2015 07:28:00 GMT")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "If-Range Checker" in index_res.text

    ok_res = client.post("/check", json={"if_range": '"v1"', "current_etag": '"v2"'})
    assert ok_res.status_code == 200
    assert ok_res.json()["status_code"] == 200

    bad_res = client.post("/check", json={"if_range": ""})
    assert bad_res.status_code == 400

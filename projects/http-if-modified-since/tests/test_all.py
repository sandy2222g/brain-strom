import pytest
from fastapi.testclient import TestClient
from imsdate.api import app
from imsdate.core import check_modified

client = TestClient(app)


def test_check_modified_cases() -> None:
    not_mod = check_modified("Wed, 21 Oct 2015 07:28:00 GMT", "Wed, 21 Oct 2015 08:28:00 GMT")
    assert not_mod == {"not_modified": True, "status_code": 304, "delta_seconds": -3600}

    same = check_modified("Wed, 21 Oct 2015 07:28:00 GMT", "Wed, 21 Oct 2015 07:28:00 GMT")
    assert same["status_code"] == 304
    assert same["delta_seconds"] == 0

    mod = check_modified("Wed, 21 Oct 2015 09:00:00 GMT", "Wed, 21 Oct 2015 08:00:00 GMT")
    assert mod == {"not_modified": False, "status_code": 200, "delta_seconds": 3600}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        check_modified("", "Wed, 21 Oct 2015 07:28:00 GMT")
    with pytest.raises(ValueError, match="Invalid HTTP-date"):
        check_modified("bad-date", "Wed, 21 Oct 2015 07:28:00 GMT")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "If-Modified-Since" in index_res.text

    ok_res = client.post(
        "/check",
        json={
            "last_modified": "Wed, 21 Oct 2015 07:28:00 GMT",
            "if_modified_since": "Wed, 21 Oct 2015 07:28:00 GMT",
        },
    )
    assert ok_res.status_code == 200
    assert ok_res.json()["status_code"] == 304

    bad_res = client.post("/check", json={"last_modified": "nope", "if_modified_since": "nope"})
    assert bad_res.status_code == 400

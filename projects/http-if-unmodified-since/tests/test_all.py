import pytest
from fastapi.testclient import TestClient
from iunsdate.api import app
from iunsdate.core import check_unmodified

client = TestClient(app)


def test_check_unmodified_cases() -> None:
    ok = check_unmodified("Wed, 21 Oct 2015 07:28:00 GMT", "Wed, 21 Oct 2015 08:28:00 GMT")
    assert ok == {"allowed": True, "status_code": 200, "delta_seconds": -3600}

    fail = check_unmodified("Wed, 21 Oct 2015 09:00:00 GMT", "Wed, 21 Oct 2015 08:00:00 GMT")
    assert fail == {"allowed": False, "status_code": 412, "delta_seconds": 3600}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        check_unmodified("", "Wed, 21 Oct 2015 07:28:00 GMT")
    with pytest.raises(ValueError, match="Invalid HTTP-date"):
        check_unmodified("bad", "Wed, 21 Oct 2015 07:28:00 GMT")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "If-Unmodified-Since" in index_res.text

    ok_res = client.post(
        "/check",
        json={
            "last_modified": "Wed, 21 Oct 2015 07:28:00 GMT",
            "if_unmodified_since": "Wed, 21 Oct 2015 07:28:00 GMT",
        },
    )
    assert ok_res.status_code == 200
    assert ok_res.json()["status_code"] == 200

    bad_res = client.post("/check", json={"last_modified": "bad", "if_unmodified_since": "bad"})
    assert bad_res.status_code == 400

import pytest
from fastapi.testclient import TestClient
from runitchk.api import app
from runitchk.core import check_range_unit

client = TestClient(app)


def test_check_range_unit_cases() -> None:
    b = check_range_unit("Range: bytes=0-499")
    assert b == {"unit": "bytes", "is_bytes": True, "supported": True}

    custom = check_range_unit("items=0-9")
    assert custom == {"unit": "items", "is_bytes": False, "supported": False}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        check_range_unit("   ")
    with pytest.raises(ValueError, match="Malformed"):
        check_range_unit("bytes 0-10")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Range Unit Checker" in index_res.text

    ok_res = client.post("/check", json={"header": "bytes=10-20"})
    assert ok_res.status_code == 200
    assert ok_res.json()["is_bytes"] is True

    bad_res = client.post("/check", json={"header": "bad"})
    assert bad_res.status_code == 400

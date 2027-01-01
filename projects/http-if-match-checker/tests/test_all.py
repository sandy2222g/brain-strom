import pytest
from fastapi.testclient import TestClient
from ifmatch.api import app
from ifmatch.core import check_if_match

client = TestClient(app)


def test_check_if_match_cases() -> None:
    ok = check_if_match('"abc"', 'If-Match: "xyz", "abc"')
    assert ok == {"matched": True, "status_code": 200, "candidates": ['"xyz"', '"abc"']}

    weak = check_if_match('W/"abc"', '"abc"')
    assert weak["matched"] is False
    assert weak["status_code"] == 412

    wild = check_if_match('"abc"', "*")
    assert wild["matched"] is True
    assert wild["status_code"] == 200


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="current_etag"):
        check_if_match("", '"abc"')
    with pytest.raises(ValueError, match="if_match"):
        check_if_match('"abc"', "   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "If-Match Checker" in index_res.text

    ok_res = client.post("/check", json={"current_etag": '"v1"', "if_match": '"v1"'})
    assert ok_res.status_code == 200
    assert ok_res.json()["status_code"] == 200

    bad_res = client.post("/check", json={"current_etag": "", "if_match": '"v1"'})
    assert bad_res.status_code == 400

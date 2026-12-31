import pytest
from dnthdr.api import app
from dnthdr.core import parse_dnt
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_dnt_cases() -> None:
    one = parse_dnt("DNT: 1")
    assert one["value"] == "1"
    assert one["do_not_track"] is True

    zero = parse_dnt("0")
    assert zero["value"] == "0"
    assert zero["do_not_track"] is False


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_dnt("   ")
    with pytest.raises(ValueError, match="Invalid DNT"):
        parse_dnt("2")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "DNT Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "1"})
    assert ok_res.status_code == 200
    assert ok_res.json()["do_not_track"] is True

    bad_res = client.post("/parse", json={"header": "yes"})
    assert bad_res.status_code == 400

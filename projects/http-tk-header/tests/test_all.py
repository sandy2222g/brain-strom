import pytest
from fastapi.testclient import TestClient
from tkhdr.api import app
from tkhdr.core import parse_tk

client = TestClient(app)


def test_parse_tk_cases() -> None:
    assert parse_tk("Tk: N") == {
        "code": "N",
        "status": "not tracking",
        "description": "Server does not track the user.",
    }
    assert parse_tk("C")["status"] == "tracking with consent"
    assert parse_tk("!")["status"] == "under construction"


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_tk("   ")
    with pytest.raises(ValueError, match="Unknown Tk"):
        parse_tk("Z")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Tk Header Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "T"})
    assert ok_res.status_code == 200
    assert ok_res.json()["status"] == "tracking"

    bad_res = client.post("/parse", json={"header": "BAD"})
    assert bad_res.status_code == 400

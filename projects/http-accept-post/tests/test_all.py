import pytest
from accpost.api import app
from accpost.core import parse_accept_post
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_accept_post_cases() -> None:
    res = parse_accept_post("Accept-Post: application/json, text/plain, APPLICATION/JSON")
    assert res == {
        "media_types": ["application/json", "text/plain"],
        "accepts_json": True,
        "count": 2,
    }

    plain = parse_accept_post("text/csv")
    assert plain == {"media_types": ["text/csv"], "accepts_json": False, "count": 1}


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_accept_post("   ")
    with pytest.raises(ValueError, match="at least one"):
        parse_accept_post("Accept-Post:   ")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Accept-Post Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "application/ld+json"})
    assert ok_res.status_code == 200
    assert ok_res.json()["accepts_json"] is True

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400

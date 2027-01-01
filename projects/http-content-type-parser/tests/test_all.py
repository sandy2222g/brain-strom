import pytest
from ctypeparse.api import app
from ctypeparse.core import parse_content_type
from fastapi.testclient import TestClient

client = TestClient(app)


def test_parse_content_type_cases() -> None:
    res = parse_content_type('Content-Type: Text/HTML; charset="UTF-8"')
    assert res == {
        "media_type": "text/html",
        "type": "text",
        "subtype": "html",
        "charset": "UTF-8",
        "params": {"charset": "UTF-8"},
    }

    multi = parse_content_type("multipart/form-data; boundary=---abc")
    assert multi["charset"] is None
    assert multi["params"]["boundary"] == "---abc"


def test_invalid_inputs() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        parse_content_type("   ")
    with pytest.raises(ValueError, match="Invalid media type"):
        parse_content_type("json")


def test_api_endpoints() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    index_res = client.get("/")
    assert index_res.status_code == 200
    assert "Content-Type Parser" in index_res.text

    ok_res = client.post("/parse", json={"header": "application/json; charset=utf-8"})
    assert ok_res.status_code == 200
    assert ok_res.json()["subtype"] == "json"

    bad_res = client.post("/parse", json={"header": ""})
    assert bad_res.status_code == 400
